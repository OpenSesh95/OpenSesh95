# ADR-0003: Split by Audience and Cadence

> **TL;DR:** Fabric vs. Estate is an audience split; shelf vs. project is a cadence split. Folders follow those two axes, nothing else.

- **Status:** Accepted

## 🧭 Context

One tree mixing infrastructure patterns, household routines, and one-off builds becomes unsearchable. Readers also differ: an engineer wants the fabric; a curious peer wants how the estate runs.

## ✅ Decision

| Axis | Split | Cadence |
|---|---|---|
| Audience | 🧵 Fabric (infrastructure) vs. 🏡 Estate (life operations) | Fabric: slow, pattern-level. Estate: seasonal. |
| Cadence | 📚 Shelves (stable functions) vs. 🗂️ Projects (time-boxed builds) | Shelves: quarterly review. Projects: start/finish. |
| Volatility | 🏗️ Architecture + ADRs vs. 🧪 Examples | ADRs: append-only. Examples: freely refreshed. |

```mermaid
quadrantChart
    title Audience vs cadence
    x-axis Slow-changing --> Fast-changing
    y-axis Estate audience --> Fabric audience
    quadrant-1 Fabric projects
    quadrant-2 Fabric shelves
    quadrant-3 Estate shelves
    quadrant-4 Estate projects
    Networking shelf: [0.2, 0.85]
    Knowledge shelf: [0.25, 0.2]
    Example build: [0.8, 0.7]
    Seasonal routine: [0.75, 0.3]
```

- 🔢 Shelves are numbered (`01-…`) so order is stable as the set grows.
- 🆕 A new folder needs a new function or a new build — not a new tool.

## ⚖️ Consequences

- ➕ Each audience gets a front door; each cadence gets its own review rhythm.
- ➕ Growth is additive: new shelves/projects slot in without renames.
- ➖ Cross-cutting topics pick a home shelf and link, rather than duplicating.

## 🔀 Alternatives considered

- **Split by vendor/product** — rejected: churns with every tool swap.
- **Split by host/node** — rejected: leaks topology and does not teach.
- **Flat chronological log** — rejected: a diary, not literature.
