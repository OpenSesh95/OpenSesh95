# Identity & Access

> **TL;DR:** Who or what may act, and how is that proven?

## 🎯 Scope

Functional literature for identity & access: patterns, interfaces, and failure modes. Product names, where mentioned in projects, are examples — the shelf outlives them.

## 🧩 Patterns

- Least privilege by default; elevation is explicit, logged, and revocable.
- Machine identities are separate from human identities.
- Recovery paths are designed before they are needed.

## 🔌 Interfaces

- **Inputs:** declared configuration and upstream health signals.
- **Outputs:** a named capability for the layer above, plus a health signal.
- **Gate:** anything irreversible, external, or spending asks a human first.

## ⚠️ Failure modes

- Credential lost → revoke one identity, not the whole estate.
- Access review overdue → surface it; silence is not approval.

## 🗂️ Projects on this shelf

_None published yet. Add via the [project template](../../../projects/_template/README.md)._
