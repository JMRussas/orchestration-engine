# Case study: inspectable AI task orchestration

**Scope:** a self-hosted prototype with a FastAPI backend, SQLite persistence, and a React interface. It demonstrates orchestration mechanisms; it does not claim production-scale distributed execution.

## Problem and constraints

A request can require dependent tasks, different model capabilities, and human review. Concurrent execution adds questions: which tasks are ready, how much spend is already committed, and what happens when a worker disappears?

## Decisions and evidence

| Decision | Why | Implementation / verification |
|---|---|---|
| Review a structured plan before execution | Make intended work inspectable before model calls execute it | [Project routes](../backend/routes/projects.py), [decomposer](../backend/services/decomposer.py), [wave tests](../tests/unit/test_waves.py) |
| Reserve estimated spend before dispatch | Account for committed budget, not only recorded usage | [Budget manager](../backend/services/budget.py), [budget tests](../tests/unit/test_budget.py) |
| Persist task state and expose progress events | Let a user inspect execution and recover context after disconnecting | [Executor](../backend/services/executor.py), [progress tests](../tests/unit/test_progress.py) |
| Recover expired external claims | A crashed worker must not block dependent work indefinitely | [Stale-claim tests](../tests/unit/test_stale_claims.py) |
| Enforce ownership at API boundaries | Authentication alone does not isolate users' projects | [Ownership integration tests](../tests/integration/test_ownership.py) |

## A recovery failure made concrete

The external-claim timeout existed as configuration but was not enforced. A worker could claim a task, crash, and leave it running indefinitely. The tick loop now checks stale claims, returns eligible tasks to pending with a retry increment, and emits a progress event. [Regression tests](../tests/unit/test_stale_claims.py).

Recovery permits another attempt; it does not guarantee exactly-once side effects. Tools that write to external systems need their own idempotency strategy.

## Boundaries

- Budget reservations use an `asyncio.Lock` and in-memory counters within one `BudgetManager`. They coordinate that process, not independent workers. Reservations are estimates, not a provider-enforced billing cap.
- SQLite WAL supports concurrent readers but serializes writes. Multi-worker deployment requires shared admission control and a deliberate persistence design.
- Model-based verification can report gaps or request review. A model verdict is not equivalent to a passing deterministic test.
- Test suites and load-test scripts are available; this case study claims no throughput, cost-saving, or adoption benchmark.

## Review or run it

Start with the [application walkthrough](demo.md), then [setup](../README.md#quick-start). Inspect [CI](../.github/workflows/ci.yml), [end-to-end tests](../tests/e2e/test_full_workflow.py), and [load-test instructions](../tests/load/README.md).
