# Saurabh Seshabhattar

🎯 **TL;DR — Senior Solutions Architect. Supply chain, data platforms, applied AI.**

A supply chain is a sensing problem before it is a planning problem. Late, dirty, or unowned signal makes every decision built on it fiction.

I build that sensing layer everywhere: data platforms, coordinating agents, simulated worlds, a personal inference grid — so the operator at 2 a.m. works from truth, not a dashboard.

---

## 🧭 What I do

Systems that survive real operators: late data, shifting constraints, 2 a.m. decisions.

- 📦 **Supply-chain systems** — demand, inventory, orders, shipments, exceptions
- 🗄️ **Enterprise data platforms** — contracts, pipelines, lineage, cost
- 🤖 **Applied AI** — the model is one part of the system, never the whole answer
- 📡 **Signals & telemetry** — freshness, quality, drift, latency, cost
- 🌍 **Simulated worlds** — synthetic environments that stress-test agents and policies
- 🧠 **Personal inference grid** — context, memory, model routing for one operator
- 🎨 **Taste curation** — profiles that guide what is kept, surfaced, made

---

## 🚢 Fork-ready tools

Small, tested tools you can fork and run today. Each repo has a quick start, CI, a security policy and a changelog.

**🤖 Agents and AI calls**
- 🚦 [gated-dispatch](https://github.com/OpenSesh95/gated-dispatch) — check every model call, get a human yes, record the cost
- 🕸️ [gated-dispatch-langgraph](https://github.com/OpenSesh95/gated-dispatch-langgraph) — the same gated loop as a LangGraph state machine
- 🚌 [coordination-bus](https://github.com/OpenSesh95/coordination-bus) — metadata-only event bus for agent fleets, with a secret screen and replay
- 🧑‍⚖️ [critic-harness](https://github.com/OpenSesh95/critic-harness) — score finished runs: computed facts, schema-checked judgment, versioned reports
- 🧠 [memory-discipline](https://github.com/OpenSesh95/memory-discipline) — every write to file-backed memory is retrieved, decided and committed

**⚙️ Ops and automation**
- 💾 [restic-runner](https://github.com/OpenSesh95/restic-runner) — print-first restic backups with named sets and a plain verdict
- 🧾 [ledger-emit](https://github.com/OpenSesh95/ledger-emit) — last-step log for scheduled jobs; a missed run shows as MISSING
- 🔌 [local-ipc](https://github.com/OpenSesh95/local-ipc) — authenticated local process messaging, no daemon
- 🗂️ [drive-janitor](https://github.com/OpenSesh95/drive-janitor) — consent-first Google Drive cleanup; dry-run by default, cannot delete
- 🍪 [session-canary](https://github.com/OpenSesh95/session-canary) — read-only check that signed-in browser sessions are still alive

**🖥️ Screens and signals**
- 📊 [sanitized-ticker](https://github.com/OpenSesh95/sanitized-ticker) — publish counters from a private stream without the stream
- 📋 [owner-board](https://github.com/OpenSesh95/owner-board) — terminal board for what's owed to you
- 🖥️ [terminal-consoles](https://github.com/OpenSesh95/terminal-consoles) — plain terminal screens fed by small snapshot producers
- 🚧 [matrix-offline-screen](https://github.com/OpenSesh95/matrix-offline-screen) — one-file maintenance screen plus a dry-run route switch

How the repos are kept: [AUDIT.md](AUDIT.md).


---

## 📦 Supply Chain

*Which SKUs stock out before replenishment could land?*

Demand, supply, inventory, and exceptions in one operational picture — drill-down to root cause, not just a red dashboard.

- 🗼 **Control tower** — stockout risk, exception triage, replenishment timing
- 🌩️ **Disruption mapping** — ports, weather, geopolitics, labor signals tied to suppliers, lanes, facilities
- 📜 **Contracts first** — source systems and data quality before any model

---

## 📡 Signals

*Is this stream clean, gapped, or spiking?*

Freshness, quality, drift, latency, and cost are product requirements. A signal nobody owns is a rumor with a timestamp.

- 💓 **Stream health** — gaps, spikes, schema drift, silent failures
- 🔀 **Corroboration** — independent reports scored against the same event
- 🧾 **Receipts** — every alert traceable to the data that fired it

---

## 🤖 Agentic Systems

*What may an agent run alone, and what waits for a human?*

Investigation, reconciliation, and exception handling with audit trails. Approval gates sit outside the model; the verifier is never the builder.

- 🚦 **Gated dispatch** — approval, cost ceilings, fail-closed execution
- 🤝 **Agent coordination** — handoffs without losing provenance; receipts for every claim crossing a boundary
- 💭 **Context governance** — what memory earns window space; packed by value density, not habit
- 🚌 **Coordination bus** — agent-to-agent messaging with typed outcomes

---

## 🌍 Simulated Worlds

*What breaks first when the world stops behaving?*

Synthetic environments where agents, policies, and supply chains fail safely before production. A simulation earns trust by predicting, not by looking plausible; a world that cannot be falsified is a screensaver.

- 🏭 **Operations worlds** — demand shocks, lead-time drift, port closures, exception storms
- 🤖 **Agent worlds** — tool use, coordination, approval gates under adversarial conditions
- 🎮 **Gaming worlds** — economies, matchmaking, player behavior as testable systems
- 🐉 **Fantasy worlds** — consistent lore, factions, consequences an agent must reason inside
- 🚀 **Sci-fi worlds** — fleets, colonies, resource constraints at inhuman scale
- 🧪 **Frozen evaluation sets** — the test does not move when the model does; golden traces carry outcomes

Failure first: find the break in simulation, not in production.

---

## 🎨 Taste Curation

*What is worth keeping, and why?*

Taste profiles for art, music, image, and text — curation as a system, not a mood board.

- 🖼️ **Profiles, not piles** — explicit criteria for keep, surface, make
- 🔍 **Reasons attached** — every kept item carries why it earned its place

---

## 🏗️ Private Infrastructure

A self-hosted layer run with cloud discipline, owned end to end, organized by function rather than vendor.

- 🌐 **Networking & identity** — how nodes reach each other, who may act, how it is proven
- 📈 **Observability** — know it is healthy before it fails loudly
- 💾 **Storage & backup** — where bytes live, how they come back, restore drills included
- ⚙️ **Automation** — what runs itself, what must ask first
- 📚 **Knowledge & media** — capture, retrieval, cataloging, serving

The machine serves the life around it: home operations, personal automation, finance watching, decisions recorded to be revisited.

---

## 🧬 How It Stacks

- 🔧 **Hardware** — home server, laptop, phone, external storage
- 🐚 **Shell & daemons** — scripts, schedulers, timers
- 📦 **Self-hosted services** — files, code registry, monitoring, DNS, search
- 🔌 **APIs & queues** — deterministic lanes first, browser only where no API exists
- ⚡ **Edge automation** — workers, ETL, shortcuts, small pollers
- 🧠 **Frontier models** — routed by task, cost printed next to capability
- 🐝 **Agent swarms** — independent verification, approval gates, cost ceilings

---

## 🛠️ How I Build

- 📜 Source systems and data contracts first. Demos last.
- 🔭 Observability, evaluation, failure modes designed in.
- ✋ Human approval where money, safety, or a customer commitment is on the line.
- 🔒 Private canonical source; public work is a distilled, one-way export.

---

## 🧭 How I Got Here

I started close to physical operations, where a bad number becomes a missed shipment — not a dashboard footnote. That pulled me into data platforms, then AI, for the same reason.

The useful question is never “can the model answer?” It is “can an operator trust this at 2 a.m.?”

---

## 📬 Contact

- 💼 [LinkedIn](https://www.linkedin.com/in/saurabhsesh)
- 🐦 [X](https://x.com/seshstack)
- ✍️ [Substack](https://saurabhseshabhattar.substack.com)
- 🦋 [Bluesky](https://bsky.app/profile/seshstack.bsky.social)
- 🌐 [Website](https://seshstack.com)
- 🤗 [Hugging Face](https://huggingface.co/seshbee)
- 🧵 [Threads](https://www.threads.com/@seshb95)
