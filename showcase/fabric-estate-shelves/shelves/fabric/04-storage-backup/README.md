# Storage & Backup

> **TL;DR:** Where do bytes live, and how do they come back?

## 🎯 Scope

Functional literature for storage & backup: patterns, interfaces, and failure modes. Product names, where mentioned in projects, are examples — the shelf outlives them.

## 🧩 Patterns

- Classify data: canonical, derived, cache. Only canonical needs heroic backup.
- Backups are verified by restore drills, not by green checkmarks.
- Portable formats outlive the tools that wrote them.

## 🔌 Interfaces

- **Inputs:** declared configuration and upstream health signals.
- **Outputs:** a named capability for the layer above, plus a health signal.
- **Gate:** anything irreversible, external, or spending asks a human first.

## ⚠️ Failure modes

- Restore untested → assume it does not exist.
- Single copy → it is a cache, whatever it is called.

## 🗂️ Projects on this shelf

_None published yet. Add via the [project template](../../../projects/_template/README.md)._
