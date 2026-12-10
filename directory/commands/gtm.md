---
description: "Derive a go-to-market strategy (motion, channel, messaging anchor, artifacts, qualification criteria) from a qualified ICP."
argument-hint: "[icp name]"
---

Paths written as `<skill dir>/…` are inside this plugin's `forward-deployed-selling` skill; load that skill first and use the directory it reports.

Run the Forward Deployed Selling `gtm` protocol for the account or argument given with the command.

1. Read `<skill dir>/references/canon.md` for definitions, then `<skill dir>/capabilities/gtm-strategy-protocol.md`.
1a. Context. Read `fds/_business/` for the Business Record (what the seller sells; without one, ask for product, ACV band, persona and channel in one message, or point to `/fds:context business`). This command is segment-level, so no Context Stack is needed; the Business Record supplies proof, buyers-so-far and team capacity for the motion table.
2. Prerequisites: ICP Record exists and is under one quarter old; otherwise run /fds:icp first.
   Consumes: ICP Record. Check project memory first (`fds/<account>/` for account records, `fds/_icp/` and `fds/_gtm/` for segment records, `fds/_business/` for the Business Record); if a consumed record is missing or stale, produce it with its own command before continuing, and say so in one line.
3. If it is present, read `<skill dir>/examples/gtm-strategy.md` before generating, and match its structure.
4. Produce: GTM Record. Lead with the artifact header (targeting, movement, protocol, gate, Output Standards).
5. Run the protocol's gate and the five Output Standards. Name any failed check in the header. Do not ship on a failed gate without surfacing it as a Method Bypass and getting confirmation.
6. Write the GTM Record to `fds/_gtm/<name>.md` and append one Ledger Entry (canon.md) to `fds/_ledger.md` in project memory.
