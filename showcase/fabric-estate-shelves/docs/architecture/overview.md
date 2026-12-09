# Architecture Overview

> **TL;DR:** Two layers — Fabric (infrastructure) under Estate (life operations) — published through a one-way sanitization gate.

## 🧱 Layers

```mermaid
flowchart TB
    subgraph Estate["🏡 Estate — life operations"]
        K[Knowledge] --- M[Media Library] --- H[Home Operations]
        P[Personal Automation] --- G[Governance] --- F[Finance Ops]
    end
    subgraph Fabric["🧵 Fabric — infrastructure"]
        N[Networking] --- I[Identity & Access] --- O[Observability]
        S[Storage & Backup] --- A[Automation] --- V[Hosting & Serving]
    end
    Estate -->|runs on| Fabric
    Fabric -->|health + cost signals| Estate
```

## 🔒 Publishing boundary

```mermaid
flowchart LR
    Private["🔐 Private canonical repo<br/>(the Blackbox)"] --> Distill["✂️ Distill<br/>rewrite, generalize"]
    Distill --> Scan["🧹 Sanitize + scan<br/>checklist + scanner"]
    Scan --> Review["👀 Human review"]
    Review --> Public["🌐 Public showcase<br/>(this repo)"]
    Public -.->|no backflow| Private
```

## 🔄 Shelf lifecycle

```mermaid
stateDiagram-v2
    [*] --> Proposed
    Proposed --> Active: function is recurring
    Active --> Mature: patterns proven in 2+ projects
    Mature --> Active: new pattern lands
    Active --> Retired: function absorbed elsewhere
    Retired --> [*]
```

## 📐 Design principles

- 🎯 **Function over product.** Shelves name jobs, not vendors. Products are examples inside a shelf.
- 🧩 **Small interfaces.** Each shelf states inputs, outputs, and failure modes.
- 🛑 **Human gates.** Anything that sends, spends, or deletes asks first.
- 📏 **Headroom.** Good enough to integrate and keep generating value; stop before local perfection.
