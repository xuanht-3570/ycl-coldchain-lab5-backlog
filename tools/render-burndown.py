"""Sprint burndown (remaining SWP per working day) computed from done/added dates in data/backlog.json.

Usage: python render-burndown.py [sprint_no]  -> progress/burndown-sprint-<n>.png + data/burndown-sprint-<n>.json
Simulated sprint: the done/added dates in backlog.json are the simulation input, the chart says so in its title.
"""
import json
import sys
from datetime import date, timedelta

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from backlog_model import DATA, load_backlog, stories  # noqa: E402
from github_api import ROOT  # noqa: E402

BLUE, ORANGE, GRAY, INK, INK2 = "#257de0", "#f47230", "#8c8c8c", "#191919", "#666666"


def working_days(start, days):
    d0 = date.fromisoformat(start)
    return [d0 + timedelta(i) for i in range(days) if (d0 + timedelta(i)).weekday() < 5]


def series(data, scores, sprint_no):
    sp = data["meta"]["sprints"][sprint_no - 1]
    days = working_days(sp["start"], sp["days"])
    items = [it for it in stories(data) if it.get("sp") == sprint_no]
    rows = []
    for d in days:
        scope = sum(scores[it["k"]]["final"] for it in items if date.fromisoformat(it.get("added", sp["start"])) <= d)
        done = sum(scores[it["k"]]["final"] for it in items if it.get("done") and date.fromisoformat(it["done"]) <= d)
        rows.append({"day": d.isoformat(), "scope": scope, "done": done, "remaining": scope - done})
    start_scope = rows[0]["scope"]
    n = len(rows)
    for i, r in enumerate(rows):  # ideal line: committed scope on day 1, 0 on the last day
        r["ideal"] = round(start_scope * (1 - i / (n - 1)), 1)
    return sp, rows


def draw(sp, rows, out):
    x = list(range(1, len(rows) + 1))
    labels = [date.fromisoformat(r["day"]).strftime("%d/%m") for r in rows]
    fig, ax = plt.subplots(figsize=(8, 4.2), dpi=150)
    ax.plot(x, [r["ideal"] for r in rows], color=GRAY, lw=2, ls="--", label="Lý tưởng")
    ax.step(x, [r["scope"] for r in rows], where="post", color=ORANGE, lw=2, label="Phạm vi (SWP cam kết)")
    ax.plot(x, [r["remaining"] for r in rows], color=BLUE, lw=2, marker="o", ms=5, label="Còn lại thực tế")
    last = rows[-1]
    ax.annotate(f"còn {last['remaining']} SWP", (x[-1], last["remaining"]), xytext=(6, 0),
                textcoords="offset points", va="center", color=INK, fontsize=9)
    ax.set_xticks(x, labels, fontsize=8, color=INK2)
    ax.tick_params(axis="y", labelsize=8, colors=INK2)
    ax.set_ylabel("SWP", color=INK2, fontsize=9)
    ax.set_ylim(0, max(r["scope"] for r in rows) + 5)
    ax.set_xlim(0.7, len(rows) + 1.3)
    ax.grid(axis="y", color="#e6e6e6", lw=0.8)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color("#cccccc")
    ax.set_title(f"Burndown {sp['name']} (giả lập) — {labels[0]} → {labels[-1]}/{rows[-1]['day'][:4]}",
                 loc="left", fontsize=11, color=INK)
    ax.legend(frameon=False, fontsize=8, loc="lower left")
    fig.tight_layout()
    fig.savefig(out)


def main(sprint_no=1):
    data, scores = load_backlog()
    sp, rows = series(data, scores, sprint_no)
    (ROOT / "progress").mkdir(exist_ok=True)
    draw(sp, rows, ROOT / "progress" / f"burndown-sprint-{sprint_no}.png")
    (DATA / f"burndown-sprint-{sprint_no}.json").write_text(json.dumps(rows, indent=1), encoding="utf-8")
    for r in rows:
        print(r)


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
