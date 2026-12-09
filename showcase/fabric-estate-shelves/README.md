# Fabric & Estate Shelves

> **TL;DR:** A public, sanitized map of a private home-lab fabric and personal estate — organized as functional literature shelves, not as a dump of internal systems. Canonical source stays private; this repo is a one-way distilled showcase.

## 🧭 What this is

- 📚 **Shelves** — stable functional categories. Each shelf holds primers, patterns, and runbook-shaped literature.
- 🗂️ **Projects** — time-boxed builds that sit on one or more shelves.
- 🧪 **Examples** — fully synthetic data. No real hosts, addresses, accounts, or people.
- 🐍 **Code slice** — a small, tested Python catalog + sanitization scanner that proves the publishing rules.

## 🚫 What this is not

- Not a mirror of a private repository.
- Not an inventory of a real network.
- Not employer code, client code, or operational credentials — ever.

## 📚 Shelf index

### Fabric — the infrastructure layer

| # | Shelf | Question it answers |
|---|---|---|
| 01 | [Networking](shelves/fabric/01-networking/README.md) | How do nodes reach each other safely? |
| 02 | [Identity & Access](shelves/fabric/02-identity-access/README.md) | Who or what may act, and how is that proven? |
| 03 | [Observability](shelves/fabric/03-observability/README.md) | How do we know it is healthy? |
| 04 | [Storage & Backup](shelves/fabric/04-storage-backup/README.md) | Where do bytes live, and how do they come back? |
| 05 | [Automation](shelves/fabric/05-automation/README.md) | What runs itself, and what must ask first? |
| 06 | [Hosting & Serving](shelves/fabric/06-hosting-serving/README.md) | How are services published to their audience? |

### Estate — the life-operations layer

| # | Shelf | Question it answers |
|---|---|---|
| 01 | [Knowledge](shelves/estate/01-knowledge/README.md) | How is what we know captured and retrieved? |
| 02 | [Media Library](shelves/estate/02-media-library/README.md) | How is a personal library cataloged and served? |
| 03 | [Home Operations](shelves/estate/03-home-operations/README.md) | How does the household run on rails? |
| 04 | [Personal Automation](shelves/estate/04-personal-automation/README.md) | Which routines are delegated, which stay human? |
| 05 | [Governance](shelves/estate/05-governance/README.md) | How are decisions recorded and revisited? |
| 06 | [Finance Operations](shelves/estate/06-finance-ops/README.md) | How are costs watched without leaking accounts? |

## 🏗️ Architecture & decisions

- [Architecture overview](docs/architecture/overview.md) — layers, flows, Mermaid diagrams.
- [ADR index](docs/adrs/README.md) — why the showcase is shaped this way.
  - [ADR-0001](docs/adrs/0001-blackbox-canonical-github-showcase.md) — private canonical repo, public showcase.
  - [ADR-0002](docs/adrs/0002-one-way-distilled-export.md) — one-way distilled export, never a sync.
  - [ADR-0003](docs/adrs/0003-split-by-audience-and-cadence.md) — split shelves by audience and cadence.

## 🛠️ Guides

- [Adding a shelf or project](docs/guides/adding-a-shelf.md)
- [Sanitization checklist](docs/guides/sanitization-checklist.md)
- [Export workflow](docs/guides/export-workflow.md)

## 🧪 Examples & code

- [Synthetic examples](examples/README.md)
- [Projects pattern](projects/README.md)

```bash
python3 -m pip install -e .          # optional; stdlib only
python3 -m fabric_estate_shelves scan .
python3 -m fabric_estate_shelves index shelves
python3 -m unittest discover -s tests -v
```

## 🌱 Scaling rule

> Add a shelf when a new *function* appears. Add a project when a new *build* appears. Never add a folder for a single host, vendor, or incident.
