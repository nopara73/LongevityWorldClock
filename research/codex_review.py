"""Isolated Step 13 readings using the local ChatGPT login. No API-key transport."""

import json
import os
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

TRANSPORT = "codex-exec-chatgpt"


class LoginRequired(RuntimeError):
    """The CLI has not been asked to start a reading."""


def environment():
    # The parent process may be configured for entirely unrelated API work.
    return {
        k: v
        for k, v in os.environ.items()
        if k.upper() == "CODEX_HOME"
        or not k.upper().startswith(("OPENAI_", "CODEX_", "AZURE_OPENAI_"))
    }


def chatgpt_login(folder, env):
    cli = shutil.which("codex")
    if not cli:
        raise LoginRequired("Install the Codex CLI and sign in with ChatGPT to run new reviews.")
    result = subprocess.run(
        [cli, "login", "status"],
        cwd=folder,
        env=env,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=30,
    )
    # Never log the status output. API-key logins can include a key fragment.
    if result.returncode or result.stdout.strip() not in (
        b"Logged in using ChatGPT",
        b"Logged in with ChatGPT",
    ):
        raise LoginRequired("Reviews require a ChatGPT login. Check 'codex login status'.")
    return cli


def command(cli, request, schema):
    # fmt: off
    return [
        cli, "exec", "--json", "--ephemeral", "--ignore-user-config", "--skip-git-repo-check",
        "-c", 'forced_login_method="chatgpt"',
        "-c", 'model_provider="openai"',
        "-c", "project_doc_max_bytes=0",
        "-c", 'developer_instructions="Use only the supplied text. Never use tools."',
        "--sandbox", "read-only", "--web-search", "disabled",
        "--no-read-memories", "--no-subagents",
        "--disable", "multi_agent_v2", "--disable", "apps", "--disable", "hooks",
        "--disable", "shell_tool", "--disable", "unified_exec",
        "--model", request["model"], "--effort", request["reasoning"]["effort"],
        "--output-schema", str(schema), "-",
    ]
    # fmt: on


def reading(stdout, request):
    """Accept exactly one fresh, completed turn containing reasoning and one answer."""
    events = [json.loads(line) for line in stdout.splitlines() if line.strip()]
    kinds = [e["type"] for e in events]
    if kinds[:2] != ["thread.started", "turn.started"] or kinds[-1] != "turn.completed":
        raise ValueError("Codex review did not complete a fresh turn")
    thread = events[0]["thread_id"]
    if not isinstance(thread, str) or not thread:
        raise ValueError("Missing Codex thread identifier")
    reported = {event["model"] for event in events if event.get("model")}
    if reported and reported != {request["model"]}:
        raise ValueError("Codex changed the review model")
    messages = []
    for event in events[2:-1]:
        item = event.get("item", {})
        if event["type"] not in ("item.started", "item.updated", "item.completed") or (
            item.get("type") not in ("agent_message", "reasoning")
        ):
            raise ValueError("Unexpected Codex event or tool use during review")
        if event["type"] == "item.completed" and item["type"] == "agent_message":
            messages.append(item["text"])
    if len(messages) != 1:
        raise ValueError("Expected exactly one Codex answer")
    # The CLI reports usage after generation. Keep the frozen acceptance limit.
    tokens = events[-1]["usage"]["output_tokens"]
    if not 0 <= tokens <= request["max_output_tokens"]:
        raise ValueError("Codex answer exceeded the frozen output limit")
    # Keep the existing validators for both generations of the review protocol.
    return dict(
        transport=TRANSPORT,
        id=thread,
        model=request["model"],
        resolved_model=next(iter(reported), None),
        status="completed",
        output=[dict(type="message", content=[dict(type="output_text", text=messages[0])])],
    )


def submitted(request):
    if request["tools"] or request["tool_choice"] != "none" or request["store"]:
        raise ValueError("Reviews require isolated, tool-free requests")
    with TemporaryDirectory(prefix="clock-review-") as folder:
        env = environment()
        cli = chatgpt_login(folder, env)
        schema = Path(folder) / "answer.json"
        schema.write_text(json.dumps(request["text"]["format"]["schema"]), encoding="utf8")
        result = subprocess.run(
            command(cli, request, schema),
            cwd=folder,
            env=env,
            input=request["input"].encode("utf8"),
            capture_output=True,
            timeout=300,
        )
        if result.returncode:
            raise RuntimeError(
                f"Codex review stopped (exit {result.returncode}). Check ChatGPT access, "
                "usage limits and the required CLI and model. No API fallback."
            )
        return reading(result.stdout, request)
