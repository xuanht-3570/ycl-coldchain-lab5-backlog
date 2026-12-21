"""Backlog data model shared by tools/*.py: Epic -> Story (scored, SWP) -> Task (hours only, <= 3 working days).

Rules (Sun* WBS standard): SWP lives on stories (items with Scope/Complexity); a story > 3 SWP is split into
tasks that carry hours; owner / sprint / status of a task default to its story's values.
"""
import json
import re
from datetime import date, timedelta
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"


def load_backlog():
    data = json.loads((DATA / "backlog.json").read_text(encoding="utf-8"))
    scores = json.loads((DATA / "swp-scores.json").read_text(encoding="utf-8"))["scores"]
    return data, scores


def epic_of(key):
    return key.split("-")[0]


def parent_of(item):
    """GitHub parent key: task -> story, sub-issue -> issue, issue -> epic."""
    return item.get("p") or epic_of(item["k"])


def stories(data):
    """Scored items (carry SWP): every non-container, non-task item."""
    return [it for it in data["items"] if "s" in it]


def tasks_of(data, key):
    return [it for it in data["items"] if it.get("task") and it["p"] == key]


def effective(data):
    """key -> item with owner/sprint/status/priority resolved (tasks inherit from their story)."""
    by_key = {it["k"]: it for it in data["items"]}
    out = {}
    for it in data["items"]:
        e = dict(it)
        if it.get("task"):
            story = by_key[it["p"]]
            for f in ("o", "sp", "st", "spec", "lb"):
                e.setdefault(f, story.get(f))
        out[it["k"]] = e
    prio = json.loads((DATA / "ft-priority.json").read_text(encoding="utf-8"))
    for e in out.values():
        fts = re.findall(r"FT-\d{3}", e.get("spec") or "")
        e["pr"] = "P1" if fts and all(prio.get(f) == "P1" for f in fts) else "P0"
    return out


def phase_label(item):
    lb = item.get("lb") or []
    return "requirements" if "clarification" in lb else "testing" if "testing" in lb else "development"


def tracker_label(item):
    return "feature" if phase_label(item) == "development" else "task"


def estimate_hours(data, scores, key):
    """Hours on the Project: tasks carry their own, stories without tasks carry SWP x rate, the rest none."""
    item = next(it for it in data["items"] if it["k"] == key)
    if item.get("task"):
        return item["h"]
    if "s" in item and not tasks_of(data, key):
        return scores[key]["hours"]
    return None


def sprint_dates(data, sprint_no):
    sp = data["meta"]["sprints"][sprint_no - 1]
    start = date.fromisoformat(sp["start"])
    return start, start + timedelta(sp["days"] - 3)  # 2-week sprint ends on the 2nd Friday
