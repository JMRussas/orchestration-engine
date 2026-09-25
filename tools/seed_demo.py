"""Add an explicitly illustrative plan to an initialized local demo database.

Run only in a disposable checkout, after registering a demo user in the app.
No model calls, fabricated completed tasks, or spend records are created.
"""

import argparse
import json
import sqlite3
import time
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--email", required=True, help="Registered demo user's email")
    args = parser.parse_args()
    db_path = Path(__file__).resolve().parents[1] / "data" / "orchestration.db"
    if not db_path.is_file():
        parser.error("Start the app and register a demo user first.")
    with sqlite3.connect(db_path) as db:
        owner = db.execute("SELECT id FROM users WHERE email = ?", (args.email,)).fetchone()
        if not owner:
            parser.error("No registered user with that email.")
        if db.execute("SELECT 1 FROM projects WHERE id = 'portfolio-demo'").fetchone():
            parser.error("Demo project already exists; no changes made.")
        now = time.time()
        db.execute(
            "INSERT INTO projects (id,name,requirements,status,owner_id,config_json,created_at,updated_at) "
            "VALUES (?,?,?,?,?,?,?,?)",
            ("portfolio-demo", "Code review pipeline — illustrative plan", "Illustrative fixture, not a model run. "
             "Review a small service: map its interfaces, inspect failure behavior and ownership in parallel, "
             "then consolidate findings for human review.", "draft", owner[0], '{"planning_rigor":"L2"}', now, now),
        )
        db.execute(
            "INSERT INTO plans (id,project_id,model_used,plan_json,status,created_at) VALUES (?,?,?,?,?,?)",
            ("portfolio-plan", "portfolio-demo", "manual demonstration fixture", json.dumps({"tasks": []}), "draft", now),
        )
        tasks = [
            ("demo-map", "Map service interfaces", "Identify API boundaries and persistence dependencies.", "ollama", 0),
            ("demo-failures", "Review failure and recovery paths", "Inspect timeouts, retries, and uncertainty handling.", "sonnet", 1),
            ("demo-ownership", "Review resource ownership", "Inspect authorization at project and task boundaries.", "sonnet", 1),
            ("demo-summary", "Consolidate findings for review", "Summarize evidence, severity, and proposed verification.", "haiku", 2),
        ]
        for task_id, title, description, tier, wave in tasks:
            db.execute(
                "INSERT INTO tasks (id,project_id,plan_id,title,description,task_type,status,model_tier,wave,created_at,updated_at) "
                "VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                (task_id, "portfolio-demo", "portfolio-plan", title, description, "code", "pending", tier, wave, now, now),
            )
        plan = {
            "summary": "Illustrative review plan. No model calls or task execution are represented.",
            "tasks": [
                {"title": title, "description": description, "task_type": "code",
                 "complexity": "simple" if tier == "ollama" else "complex" if tier == "sonnet" else "medium",
                 "depends_on": [[], [0], [0], [1, 2]][index], "tools_needed": []}
                for index, (_, title, description, tier, _) in enumerate(tasks)
            ],
        }
        db.execute("UPDATE plans SET plan_json = ? WHERE id = 'portfolio-plan'", (json.dumps(plan),))
        db.executemany("INSERT INTO task_deps (task_id,depends_on) VALUES (?,?)", [
            ("demo-failures", "demo-map"), ("demo-ownership", "demo-map"),
            ("demo-summary", "demo-failures"), ("demo-summary", "demo-ownership"),
        ])
    print("Added illustrative plan; no tasks executed and no model usage recorded.")


if __name__ == "__main__":
    main()
