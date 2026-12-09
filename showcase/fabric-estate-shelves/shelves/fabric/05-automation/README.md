# Automation

> **TL;DR:** What runs itself, and what must ask first?

## 🎯 Scope

Functional literature for automation: patterns, interfaces, and failure modes. Product names, where mentioned in projects, are examples — the shelf outlives them.

## 🧩 Patterns

- Automate the reversible; gate the irreversible.
- Scheduled work is delta-first: report changes, not the world.
- Every automation names its owner, cadence, and kill switch.

## 🔌 Interfaces

- **Inputs:** declared configuration and upstream health signals.
- **Outputs:** a named capability for the layer above, plus a health signal.
- **Gate:** anything irreversible, external, or spending asks a human first.

## ⚠️ Failure modes

- Runaway job → kill switch first, post-mortem second.
- Silent success → log a one-line receipt anyway.

## 🗂️ Projects on this shelf

_None published yet. Add via the [project template](../../../projects/_template/README.md)._
