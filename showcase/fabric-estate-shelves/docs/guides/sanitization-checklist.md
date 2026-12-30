# Sanitization Checklist

> **TL;DR:** If it could identify a real person, place, account, or machine, it does not ship. Synthetic or silent.

## ✅ Before every export

- [ ] No internal hostnames, node names, or network topology.
- [ ] No IP addresses, MAC addresses, or precise locations.
- [ ] No secrets, tokens, keys, passwords, or session material — including in history and screenshots.
- [ ] No personal names, emails, phone numbers, or account identifiers.
- [ ] No employer, client, or third-party proprietary code or documents.
- [ ] Examples use invented names and `example.invalid` domains.
- [ ] Diagrams show functions and flows, not real addresses or wiring.
- [ ] `python3 -m fabric_estate_shelves scan .` reports zero findings.
- [ ] A human read the final diff once, slowly.

## 🧹 Scanner scope

The bundled scanner flags address-like, email-like, and secret-like patterns. It is a seatbelt, not a proof: the checklist and the human read are the gate.
