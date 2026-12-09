# Finance Operations

> **TL;DR:** How are costs watched without leaking accounts?

## 🎯 Scope

Functional literature for finance operations: patterns, interfaces, and failure modes. Product names, where mentioned in projects, are examples — the shelf outlives them.

## 🧩 Patterns

- Track categories and trends publicly; accounts stay private.
- Every recurring cost has an owner and a renewal date.
- Review triggers beat hard ceilings for lumpy spend.

## 🔌 Interfaces

- **Inputs:** declared configuration and upstream health signals.
- **Outputs:** a named capability for the layer above, plus a health signal.
- **Gate:** anything irreversible, external, or spending asks a human first.

## ⚠️ Failure modes

- Renewal surprise → it was not on the register.
- Cost without owner → cancel or adopt it, on the record.

## 🗂️ Projects on this shelf

_None published yet. Add via the [project template](../../../projects/_template/README.md)._
