"""Thin wrappers around the `gh` CLI plus shared backlog loading, used by the tools/*.py scripts."""
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
REPO = "xuanht-3570/ycl-coldchain-lab5-backlog"
OWNER = "xuanht-3570"
MAP_FILE = DATA / "github-map.json"


def _run(args, stdin=None):
    res = subprocess.run(["gh", *args], input=stdin, capture_output=True, text=True, encoding="utf-8")
    if res.returncode != 0:
        raise RuntimeError(f"gh {' '.join(args[:3])} failed: {res.stderr.strip()}")
    return res.stdout


def graphql(query, **variables):
    """Run a GraphQL query; variables are sent as a JSON body so types (int, list) survive."""
    body = json.dumps({"query": query, "variables": variables})
    out = json.loads(_run(["api", "graphql", "--input", "-"], stdin=body))
    if out.get("errors"):
        raise RuntimeError(json.dumps(out["errors"], ensure_ascii=False))
    return out["data"]


def rest(method, path, payload=None):
    args = ["api", "-X", method, path]
    if payload is None:
        return json.loads(_run(args) or "null")
    return json.loads(_run([*args, "--input", "-"], stdin=json.dumps(payload)) or "null")


def load_backlog():
    data = json.loads((DATA / "backlog.json").read_text(encoding="utf-8"))
    scores = json.loads((DATA / "swp-scores.json").read_text(encoding="utf-8"))["scores"]
    return data, scores


def load_map():
    return json.loads(MAP_FILE.read_text(encoding="utf-8")) if MAP_FILE.exists() else {}


def save_map(mapping):
    MAP_FILE.write_text(json.dumps(mapping, ensure_ascii=False, indent=1), encoding="utf-8")


def epic_of(key):
    return key.split("-")[0]


def parent_of(item):
    """Parent key on GitHub: sub-issue -> its parent issue; issue -> its epic."""
    return item.get("p") or epic_of(item["k"])
