# One-minute application walkthrough

[Watch the walkthrough](media/walkthrough.mp4) · [Engineering case study](case-study.md)

![Actual application showing a review plan and task waves](media/plan.png)

This recording uses the real React interface and FastAPI/SQLite backend with an explicitly illustrative four-task plan. All tasks remain pending. It demonstrates navigation, dependencies, task inspection, and the budget interface; it does not represent a model run, measured cost savings, or live execution.

| Time | What to inspect |
|---|---|
| 0–10 seconds | Requirements and the draft plan, before approval |
| 10–20 seconds | A task's description and dependency details |
| 20–30 seconds | Three waves: map interfaces, review two concerns in parallel, consolidate |
| 30–40 seconds | The task inspection page |
| 40–50 seconds | Usage and budget; no model usage is recorded in this fixture |
| 50–60 seconds | Return to the plan |

## Reproduce this fixture

Use a disposable checkout and follow the [setup instructions](../README.md#quick-start). Build the frontend so FastAPI serves it. Bind the server to `127.0.0.1` and use a fresh local database. No provider key is needed to inspect this fixture.

1. Start the app and register a local demo account.
2. Run `python tools/seed_demo.py --email <your-demo-account-email>` from the repository root.
3. Open `/project/portfolio-demo` in the app. Expand the plan, select a task, and inspect the task waves and budget page.

The script requires an existing registered user and refuses to overwrite its demo project. It adds pending tasks and a draft plan; it never calls a model or starts execution.

For actual planning and execution, configure a provider and follow the [Hello World walkthrough](../README.md#hello-world--ui-walkthrough). Inspect the [budget boundary](case-study.md#boundaries) before treating estimates as spending guarantees.
