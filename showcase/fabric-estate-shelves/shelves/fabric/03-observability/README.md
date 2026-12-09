# Observability

> **TL;DR:** How do we know it is healthy?

## 🎯 Scope

Functional literature for observability: patterns, interfaces, and failure modes. Product names, where mentioned in projects, are examples — the shelf outlives them.

## 🧩 Patterns

- Every service emits a heartbeat, a health signal, and a cost signal where relevant.
- Alerts name the user-visible symptom first, the cause second.
- Dashboards answer one question each.

## 🔌 Interfaces

- **Inputs:** declared configuration and upstream health signals.
- **Outputs:** a named capability for the layer above, plus a health signal.
- **Gate:** anything irreversible, external, or spending asks a human first.

## ⚠️ Failure modes

- Signal silent → treat absence as failure, not as calm.
- Alert storm → group by root function, page once.

## 🗂️ Projects on this shelf

_None published yet. Add via the [project template](../../../projects/_template/README.md)._
