"""Exercise fresh reviews without a real model, login or API key."""

import json
from pathlib import Path
from subprocess import CompletedProcess

import pytest

from research import codex_review as cli
from research import review
from research.review import OPTIONS
from research.selection import reviewer

SCHEMA = {
    "type": "object",
    "properties": {"r1": {"type": "string", "enum": ["yes", "no"]}},
    "required": ["r1"],
    "additionalProperties": False,
}
REQUEST = {**OPTIONS, "input": "Synthetic μg comparison", "text": {"format": {"schema": SCHEMA}}}
LOGIN = b"Logged in using ChatGPT\n"


def events(thread="one", item="agent_message"):
    stream = [
        dict(type="thread.started", thread_id=thread),
        dict(type="turn.started"),
        dict(type="item.completed", item=dict(type=item, text='{"r1":"yes"}')),
        dict(type="turn.completed", usage=dict(output_tokens=8)),
    ]
    return b"\n".join(json.dumps(event).encode() for event in stream)


@pytest.fixture
def commands(monkeypatch):
    for key in ("OPENAI_API_KEY", "CODEX_API_KEY", "OPENAI_BASE_URL", "CODEX_AUTH_JSON"):
        monkeypatch.setenv(key, "must-not-reach-cli")
    monkeypatch.setattr(cli.shutil, "which", lambda name: "codex")
    calls = []

    def run(cmd, **kwargs):
        assert "must-not-reach-cli" not in kwargs["env"].values()
        if cmd[1:] == ["login", "status"]:
            return CompletedProcess(cmd, 0, LOGIN)
        assert cmd[1] == "exec" and cmd[-1] == "-"
        assert "--ephemeral" in cmd and "--ignore-user-config" in cmd
        assert 'forced_login_method="chatgpt"' in cmd and 'model_provider="openai"' in cmd
        assert cmd[cmd.index("--model") + 1] == OPTIONS["model"]
        assert cmd[cmd.index("--effort") + 1] == OPTIONS["reasoning"]["effort"]
        assert kwargs["input"] == REQUEST["input"].encode()
        path = Path(cmd[cmd.index("--output-schema") + 1])
        assert path.parent == Path(kwargs["cwd"]) and json.loads(path.read_text()) == SCHEMA
        calls.append(path.parent)
        return CompletedProcess(cmd, 0, events(str(len(calls))))

    monkeypatch.setattr(cli.subprocess, "run", run)
    return calls


@pytest.mark.parametrize("prefix", ["", "input-"])
def test_separate_codex_readings_then_offline_replay(tmp_path, monkeypatch, commands, prefix):
    monkeypatch.setattr(reviewer, "HERE", tmp_path)
    jobs = [({"metric": 1, "batch": "example"}, REQUEST, {})]
    for _ in range(2):
        reviewer.run_jobs(tmp_path / "cache", jobs, prefix)
    assert len(commands) == len(set(commands)) == 2
    assert all(not d.exists() for d in commands)
    a, b = (reviewer.read(f"{prefix}readings-{n}.json")[0] for n in (1, 2))
    assert a["receipt"] != b["receipt"]
    assert a["transport"] == b["transport"] == cli.TRANSPORT
    assert a["answer"] == b["answer"] == {"r1": "yes"}


@pytest.mark.parametrize("status", [b"Logged in using an API key", b"Not logged in", LOGIN])
def test_no_fallback_on_missing_login_or_exec_failure(monkeypatch, status):
    monkeypatch.setattr(cli.shutil, "which", lambda name: "codex")
    calls = []

    def fail(cmd, **kwargs):
        calls.append(cmd[1])
        if cmd[1] == "login":
            return CompletedProcess(cmd, 0, status)
        return CompletedProcess(cmd, 1, b"", b"usage limit reached")

    monkeypatch.setattr(cli.subprocess, "run", fail)
    with pytest.raises(RuntimeError, match="ChatGPT"):
        cli.submitted(REQUEST)
    assert calls == (["login", "exec"] if status == LOGIN else ["login"])


def test_unexpected_events_and_invalid_readings_stop():
    for stream in (
        events(item="command_execution"),
        events(item="mcp_tool_call"),
        events().replace(b"turn.completed", b"turn.failed"),
        events().replace(b'"output_tokens": 8', b'"output_tokens": 5000'),
        events().replace(b'"thread_id":', b'"model":"other","thread_id":'),
        events() + b"\n" + events("two"),
    ):
        with pytest.raises(ValueError):
            cli.reading(stream, REQUEST)


def test_original_batch_stops_before_review_and_can_retry(tmp_path, monkeypatch):
    monkeypatch.setattr(cli.shutil, "which", lambda name: None)
    monkeypatch.setattr(review, "payload", lambda entry: REQUEST)
    case = tmp_path / "1.json"
    case.write_text('{"metric":1}')
    dest = tmp_path / "primary"
    dest.mkdir()
    with pytest.raises(cli.LoginRequired):
        review.request_once(case, dest, {"requests": {"1": review.digest(REQUEST)}})
    assert not list(dest.iterdir())
