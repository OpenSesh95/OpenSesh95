# Repo audit, December 2026

A stock-take of the public repos on this account: what each one is, what was cleaned up, and the one layout every repo now follows.

## The standard

Every repo here aims for the same anatomy:

1. A README with a TL;DR, what it does and why, how it is put together, how to run and test it, a worked example, and its version history.
2. A LICENSE at the root.
3. A manifest (`pyproject.toml` or `package.json`) with dev tools pinned.
4. Real `src/` and `tests/`, and no empty placeholder folders.
5. CI that runs lint and tests on every push and pull request, with a read-only token.
6. A `SECURITY.md` for private vulnerability reports.
7. A `CHANGELOG.md`, semantic versioning.
8. An `examples/` folder with something that runs.
9. A `.gitignore` for the language.
10. A Dockerfile only where it runs the code that is there.

## What changed

- Empty scaffold folders came out, and missing security policies, changelogs and CI went in, across the public repos.
- `coordination-bus` had a syntax error on main from a bad text replace. The fix is a two-word change, and the test suite passes again.
- Bookmark forks of other people's projects are being archived, so the repo list shows original work.

## Security pass

- Full git history of every repo was scanned for committed credentials. Nothing live was found. The matches were test fixtures: fake keys that detectors are tested against.
- Dependencies were checked with pip-audit, npm audit and GitHub's advisories. Python packages are clean. The site's build tooling has advisories in an image-optimisation dependency, which runs only at build time.
- Workflows were checked for `pull_request_target`, script injection and piped installs. None were found. Every workflow is moving to a read-only token.

## Public repos

| Repo | What it is |
|---|---|
| gated-dispatch | A safety-and-receipts layer for AI model calls: each call is checked, a human approves it, and the cost is recorded. |
| gated-dispatch-langgraph | The same approval-gated loop rebuilt as a LangGraph state machine, to show what the framework changes. |
| coordination-bus | A metadata-only event bus for agent fleets: typed events, a secret screen, spool-and-replay delivery. |
| critic-harness | After-the-fact run evaluation: computed facts, schema-checked judgment, versioned reports. |
| ledger-emit | A deterministic last-step log for scheduled jobs: missing runs show as MISSING, failures spool. |
| local-ipc | Authenticated local process communication with an owner registry, no daemon. |
| memory-discipline | Write discipline for file-backed memory: every change is retrieved, decided and committed. |
| sanitized-ticker | Publishes aggregate counters from a private event stream without publishing the stream. |
| matrix-offline-screen | A single-file "deployment underway" screen plus a dry-run-first route switcher. |
| drive-janitor | A consent-first Google Drive janitor: dry-run by default, and it cannot delete. |
| session-canary | A read-only health check that records whether signed-in browser sessions are still alive. |
| owner-board | A terminal board for what's owed to you, with approve, defer and done by alias. |
| terminal-consoles | Plain terminal screens fed by small snapshot producers over a stdlib-only feed. |
| restic-runner | A print-first wrapper for restic backups (its build lands next). |
| curated-repos | An annotated reading list of open-source agent infrastructure. |
| website | The source for the personal site. |
