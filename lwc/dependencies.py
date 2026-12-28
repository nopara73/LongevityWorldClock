"""Fingerprints of consumed values, separate from release/file integrity hashes.

Never persist a participant's key, index or reading here. One digest covers
an entire table, including order, missingness, labels and numeric types.
"""

import ast
import hashlib
import json
import os
import sys
import tempfile
from functools import lru_cache
from importlib.metadata import version
from pathlib import Path

import numpy as np

from .files import ROOT, lines, read_json, sha256, write_json


def digest(value):
    text = json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(text.encode("utf8")).hexdigest()


def array(values):
    """Hash numeric bytes or unambiguous, length-delimited strings in row order."""
    a = np.asarray(values)
    h = hashlib.sha256(digest([a.dtype.str, a.shape]).encode())
    if a.dtype.hasobject or a.dtype.kind in "SU":
        # Object buffers contain process-specific pointers.
        for v in a.ravel():
            s = (type(v).__name__ + ":" + repr(v)).encode("utf8")
            h.update(len(s).to_bytes(8, "little"))
            h.update(s)
    else:
        h.update(np.ascontiguousarray(a).tobytes())
    return h.hexdigest()


def table(frame):
    """The index ties a reading to a participant. Identical marginal values do not suffice."""
    return digest([array(frame.index), [(str(k), array(frame[k])) for k in frame]])


def ast_key(text, names=()):
    """Ignore formatting, comments, module documentation and command-line entry points."""
    tree = ast.parse(text)
    selected = set(names)
    body = []
    for node in tree.body:
        if isinstance(node, ast.If) and isinstance(node.test, ast.Compare):
            test = node.test.left
            if isinstance(test, ast.Name) and test.id == "__name__":
                continue
        if isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant):
            continue
        if names:
            key = getattr(node, "name", None)
            if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
                key = node.targets[0].id
            if key not in names:
                if isinstance(node, ast.ClassDef):
                    for sub in node.body:
                        if isinstance(sub, ast.FunctionDef) and f"{key}.{sub.name}" in selected:
                            selected.remove(f"{key}.{sub.name}")
                            if ast.get_docstring(sub, clean=False) is not None:
                                sub.body.pop(0)
                            body.append(ast.dump(sub, include_attributes=False))
                continue
            selected.discard(key)
        for child in ast.walk(node):
            if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                if ast.get_docstring(child, clean=False) is not None:
                    child.body.pop(0)
        body.append(ast.dump(node, include_attributes=False))
    if selected:
        raise ValueError(f"Unverified definitions: {sorted(selected)}")
    return digest(body)


@lru_cache(maxsize=128)
def _method(text, names):
    return ast_key(text, names)


def method(*parts):
    """Explicit numerical modules and/or named definitions, not the repository revision."""
    keys = {}
    for part in parts:
        path, _, names = part.partition(":")
        source = ROOT / (path if path.endswith(".c") else path + ".py")
        text = source.read_text(encoding="utf8")
        keys[part] = digest(text) if path.endswith(".c") else _method(text, tuple(names.split()))
    return digest(keys)


@lru_cache(maxsize=1)
def runtime():
    """Exact numerical package versions, independent of installation paths."""
    return [list(sys.version_info[:2]), *(version(p) for p in ("numpy", "pandas", "scipy"))]


def definitions():
    """Tie IDs to the actual quantity, units, methods and distinct estimates."""
    specs = {
        r["metric"]: {k: r.get(k) for k in ("unit", "definition")}
        for r in lines("quantification")
        if r["decision"] == "retain"
    }
    for r in lines("methods"):
        if r["keep"] in specs:
            specs[r["keep"]]["methods"] = [sorted(r["alternatives"]), r["policy"]]
    for r in lines("estimators"):
        for m in r["estimates"]:
            if m["metric"] in specs:
                specs[m["metric"]]["basis"] = m["basis"]
    return {k: digest(v) for k, v in specs.items()}


def write_atomic(path, obj):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        name = Path(tmp.name)
    try:
        write_json(name, obj)
        os.replace(name, path)
    finally:
        name.unlink(missing_ok=True)


def verified(path, inputs, receipt):
    """A key match without the actual previously verified output is a cache miss."""
    return (
        isinstance(receipt, dict)
        and receipt.get("inputs") == digest(inputs)
        and path.is_file()
        and receipt.get("output") == sha256(path)
    )


def artifact(path, inputs):
    return {"inputs": digest(inputs), "output": sha256(path)}


def optional(path):
    """An absent or interrupted local cache is never evidence of a successful run."""
    try:
        obj = read_json(path)
        return obj if isinstance(obj, dict) else {}
    except (FileNotFoundError, ValueError):
        return {}
