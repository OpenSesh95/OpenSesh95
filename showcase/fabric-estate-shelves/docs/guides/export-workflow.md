# Export Workflow

> **TL;DR:** Distill a package, scan it, read it, publish it. In that order, every time.

## 🔄 Steps

```mermaid
flowchart LR
    A[Pick a pattern] --> B[Rewrite generally]
    B --> C[Invent synthetic examples]
    C --> D[Run scanner]
    D -->|findings| B
    D -->|zero| E[Human diff read]
    E --> F[Publish package]
```

1. **Pick** one pattern worth teaching; scope the package to it.
2. **Rewrite** in functional terms — jobs and interfaces, not products and hosts.
3. **Invent** synthetic data; never transform real data by small edits.
4. **Scan** with the bundled tool; fix findings at the source text.
5. **Read** the full diff as a stranger would.
6. **Publish** as one reviewable package; note the shelf/project it updates.
