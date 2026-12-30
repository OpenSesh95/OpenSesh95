# ADR-0001: Blackbox Canonical, GitHub Showcase

> **TL;DR:** The private repository is the source of truth. GitHub holds a curated showcase, not the estate itself.

- **Status:** Accepted

## 🧭 Context

A personal fabric mixes public-worthy engineering with private topology, accounts, and household detail. Publishing the real repo — even scrubbed once — invites drift: the next commit reintroduces what the scrub removed.

## ✅ Decision

- 🔐 A private, self-hosted repository (the **Blackbox**) is canonical for all fabric/estate source and records.
- 🌐 GitHub carries only a **showcase**: functional literature, synthetic examples, and small self-contained code slices.
- 🏷️ Showcase material is written *for* the public audience from the start, not redacted after the fact.

## ⚖️ Consequences

- ➕ Public work is safe by construction; private detail has no path in.
- ➕ The showcase reads as literature, not as leaked operations.
- ➖ Some duplication of effort: patterns are rewritten in general form.
- ➖ The showcase lags reality by design. That lag is a feature.

## 🔀 Alternatives considered

- **Public monorepo with secrets kept out** — rejected: topology and habit leak through ordinary commits.
- **Fully private, nothing published** — rejected: loses the portfolio and teaching value.
- **Mirror with automated redaction** — rejected: see ADR-0002.
