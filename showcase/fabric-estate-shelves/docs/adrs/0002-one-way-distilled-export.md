# ADR-0002: One-Way Distilled Export

> **TL;DR:** Material flows private → distilled → public, in that direction only, by hand-shaped export. No sync, no mirror, no backflow.

- **Status:** Accepted

## 🧭 Context

Automated mirroring optimizes for freshness. Freshness is exactly what a showcase must not have: it would publish internal names, addresses, and half-finished operational detail before anyone reviews them.

## ✅ Decision

```mermaid
sequenceDiagram
    participant B as 🔐 Blackbox (private)
    participant D as ✂️ Distiller (human + agent)
    participant S as 🧹 Scanner + checklist
    participant G as 🌐 GitHub showcase
    B->>D: pattern worth teaching
    D->>D: rewrite generally, invent synthetic data
    D->>S: candidate package
    S-->>D: findings (must be zero)
    D->>G: publish distilled package
    Note over G,B: no path back
```

- 📦 Exports are **packages** (a shelf update, a project write-up), not commits.
- 🧪 Every example is synthetic: invented names, `example.invalid` domains, no addresses.
- 🧹 The scanner in `src/` plus the [sanitization checklist](../guides/sanitization-checklist.md) gate every export.
- 🚫 Public issues/PRs never merge back into the Blackbox automatically; ideas are re-authored privately if adopted.

## ⚖️ Consequences

- ➕ Review happens at package granularity, where judgment is cheap.
- ➕ A mistake is contained to one package and is visible in one diff.
- ➖ Publishing is slower. Accepted: cadence is set by ADR-0003, not by commit rate.

## 🔀 Alternatives considered

- **Two-way sync with filters** — rejected: filter misses become disclosures.
- **Manual copy-paste** — rejected: unrepeatable and unscanned.
