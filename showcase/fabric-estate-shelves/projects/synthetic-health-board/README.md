# Synthetic Health Board

> **TL;DR:** A fictional status board showing how observability literature becomes a small, gated, readable surface.

- **Status:** Example (entirely synthetic)
- **Shelves:** [Observability](../../shelves/fabric/03-observability/README.md) · [Hosting & Serving](../../shelves/fabric/06-hosting-serving/README.md)
- **Audience:** Fabric readers

## 🎯 Problem

Health signals exist per service; humans need one glanceable answer: *what needs attention?*

## 🧩 Design

```mermaid
flowchart LR
    A[Service heartbeats] --> B[Aggregator]
    B --> C{Anything red?}
    C -->|no| D[One calm line]
    C -->|yes| E[Named symptom + owner]
```

## 🧪 Synthetic example

See [synthetic health report](../../examples/synthetic-health-report.md).

## ⚠️ Failure modes & gates

- Missing heartbeat renders as **unknown**, never as green.
- The board is read-only; acting on a red item is a human step.

## 📏 Stop line

One screen, three states. Charts belong to the observability shelf, not here.
