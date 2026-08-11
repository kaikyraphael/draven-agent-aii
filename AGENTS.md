# Agents guidelines for Draven Agent AI (MVP)

- Each agent implements a perform(task, ctx) method and returns a TaskResult.
- Agents must not access secrets directly; use ExecutionContext for secret access.
- Destructive actions must mark tasks with metadata['requires_approval']=True and require human approval.
- Keep agents deterministic for tests; real models may be connected later.
