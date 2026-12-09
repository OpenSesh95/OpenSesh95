# Governance

> **TL;DR:** How are decisions recorded and revisited?

## 🎯 Scope

Functional literature for governance: patterns, interfaces, and failure modes. Product names, where mentioned in projects, are examples — the shelf outlives them.

## 🧩 Patterns

- Big choices get an ADR; small choices get a dated line.
- Rules carry their reason and their review date.
- Retire rules openly; tombstones beat silent deletion.

## 🔌 Interfaces

- **Inputs:** declared configuration and upstream health signals.
- **Outputs:** a named capability for the layer above, plus a health signal.
- **Gate:** anything irreversible, external, or spending asks a human first.

## ⚠️ Failure modes

- Rule without reason → re-derive it or retire it.
- Two rules conflict → surface, never silently pick.

## 🗂️ Projects on this shelf

_None published yet. Add via the [project template](../../../projects/_template/README.md)._
