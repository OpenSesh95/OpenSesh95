# Networking

> **TL;DR:** How do nodes reach each other safely?

## 🎯 Scope

Functional literature for networking: patterns, interfaces, and failure modes. Product names, where mentioned in projects, are examples — the shelf outlives them.

## 🧩 Patterns

- Private overlay first; public exposure is the exception, named per service.
- Name services by function; addresses are an implementation detail.
- Segment by trust: guests, household, and infrastructure never share a flat plane.

## 🔌 Interfaces

- **Inputs:** declared configuration and upstream health signals.
- **Outputs:** a named capability for the layer above, plus a health signal.
- **Gate:** anything irreversible, external, or spending asks a human first.

## ⚠️ Failure modes

- Overlay unreachable → services fail closed, local access still works.
- DNS stale → health checks report the name, not just the address.

## 🗂️ Projects on this shelf

_None published yet. Add via the [project template](../../../projects/_template/README.md)._
