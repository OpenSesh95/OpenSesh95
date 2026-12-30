# Hosting & Serving

> **TL;DR:** How are services published to their audience?

## 🎯 Scope

Functional literature for hosting & serving: patterns, interfaces, and failure modes. Product names, where mentioned in projects, are examples — the shelf outlives them.

## 🧩 Patterns

- Each service declares its audience: household, guests, or public.
- Short, stable, function-named links for humans.
- Adopt proven components; build only the differentiating layer.

## 🔌 Interfaces

- **Inputs:** declared configuration and upstream health signals.
- **Outputs:** a named capability for the layer above, plus a health signal.
- **Gate:** anything irreversible, external, or spending asks a human first.

## ⚠️ Failure modes

- Audience unclear → default to household-only.
- Link rot → rename the function once, redirect forever.

## 🗂️ Projects on this shelf

_None published yet. Add via the [project template](../../../projects/_template/README.md)._
