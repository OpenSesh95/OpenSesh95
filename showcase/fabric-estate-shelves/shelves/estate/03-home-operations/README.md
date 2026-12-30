# Home Operations

> **TL;DR:** How does the household run on rails?

## 🎯 Scope

Functional literature for home operations: patterns, interfaces, and failure modes. Product names, where mentioned in projects, are examples — the shelf outlives them.

## 🧩 Patterns

- Recurring chores become checklists with owners and cadences.
- Maintenance is scheduled from evidence, not memory.
- Household data stays household-scoped by default.

## 🔌 Interfaces

- **Inputs:** declared configuration and upstream health signals.
- **Outputs:** a named capability for the layer above, plus a health signal.
- **Gate:** anything irreversible, external, or spending asks a human first.

## ⚠️ Failure modes

- Missed cadence → reschedule visibly; never silently drop.
- Vendor visit → log what changed, in plain language.

## 🗂️ Projects on this shelf

_None published yet. Add via the [project template](../../../projects/_template/README.md)._
