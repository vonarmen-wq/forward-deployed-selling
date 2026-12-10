# Forward Deployed Selling

The sales method your Claude can run.

Forward Deployed Selling is a Claude plugin for enterprise sales in a market where the buyer has researched you, your competitors and the build-it-yourself option before your first message arrives. Thirteen commands take an account from a qualified target to a sourced thesis, a scored deal and a coaching plan, and every figure carries its source or its method.

## What you get

| Say | Run | Get |
| --- | --- | --- |
| "Here's what we sell" | fds:context --business | A Business Record every other command reads, so you say it once |
| "What do we know about this account?" | fds:context (account) | A five-layer Context Stack from your CRM, mail, calendar, files and the public web, every row sourced |
| "Who should we be selling this to?" | fds:icp | A qualified Ideal Customer Profile: market, persona, channel, disqualifiers |
| "Write something that earns the meeting" | fds:thesis (account) | A sourced thesis and a one-page provocation, every figure labeled, reviewed by an agent that did not write it |
| "Prep me for Thursday" | fds:profile (name at account) | Who the person is in the deal, what moves them, what blocks them |
| "Is this deal real?" | fds:score (account) | Movement, readiness and velocity scores, a tier, and the next action |
| "It's gone quiet" | fds:revise (account) silence | A re-fetch of the evidence at the computed window, then a revised thesis or the finding that the account is dormant |
| "Help me unstick this" | fds:coach (account) | A five-section diagnosis addressed to you, with no text addressed to the prospect |
| "Should we walk away?" | fds:disqualify (account) | A fit verdict with its source, and the note to send if the answer is no |

Also fds:gtm, fds:diagnose, fds:frame, fds:velocity and fds:converge. The full table with inputs and outputs is in SKILL.md.

## How it holds up

A research agent fetches the sources and returns an evidence table where every KNOWN row carries the page it was read from; the thesis cites nothing the agent did not return. Private companies get their own evidence ladder: careers page, pricing and release notes, regulatory filings that private companies still make, investor pages, reviews, tech-stack footprint and dated snapshots of their own site, with ten named inference methods and a triangulation rule, and a low-confidence row never carries the headline. A reviewer agent grades every artifact it did not write against five output standards and the Pride Test. Pressure is named, not obeyed: ask it to skip a stage and it names the rule, states the cost, and asks you to confirm. A ledger records every artifact with its prediction and later its outcome.

## This build

This is the build listed in the Claude plugin directory: the full method, commands and agents, with no hooks, scripts or pre-granted tools, because the directory accepts those only from Verified organizations. Claude Code asks before the first web fetch or file write, and the labeling rules are carried by the skill and the commands. The build with the two enforcement hooks installs from the repository as a marketplace; the repository README explains how.

## What this plugin runs, reads and sends

Nothing runs but Claude. There are no hooks, scripts, MCP servers, package installs or telemetry in this build. The research agent reads public web pages for the account you name through Claude Code's own search and fetch tools. The context agent reads the CRMs, mailboxes, calendars and file stores you have already connected to Claude Code, read-only, scoped to one account. Records are Markdown files under fds in your project; nothing leaves your machine except those web requests and the model calls Claude Code already makes.

## License and marks

Copyright 2026 Caerus Capital Group, LLC. Apache 2.0, as set in plugin.json. The "Forward Deployed Selling" name and the "FDS Certified" mark are held by Caerus Capital Group, LLC; a trademark application is pending, and use of the name in commercial contexts requires separate licensing. The author is Angel Armendariz, a twenty-year enterprise sales practitioner and innovation advisor to Fortune 500 enterprises.
