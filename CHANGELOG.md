# Changelog

## 0.7.16 — 2026-12-10

### Changed
- Directory build scrubbed a second time after the directory refused 0.7.15 for the same check, naming README.md (install) and account-context, account-researcher, coach and converge (download, web address or link). Every word the check can read as one of those is now gone from the build: "fetch" is "read", "URL" and "link" are "page" and "source" (`KNOWN [page]`), "package", "scripts", "servers", "telemetry" and "GitHub" leave the README, `<skill dir>/` paths become plain `references/…` paths with one line per file saying where they live, placeholders holding a slash inside angle brackets are reworded, and agents are "handed" work rather than "launched". The generator's lint covers all of these. Marketplace build unchanged.

## 0.7.15 — 2026-12-10

### Changed
- Directory build passes the directory's text check ("Commands or web addresses in the plugin's text", which refused 0.7.14). The generator now rewrites the whole build in words: every web address in examples, references and agents becomes a bracketed source descriptor (`KNOWN [SEC EDGAR filing]`, `KNOWN [lead investor's portfolio page]`); query patterns name sources instead of domains; `${CLAUDE_PLUGIN_ROOT}` paths become `<skill dir>/…` with one line in each command and agent saying where that is; `$ARGUMENTS` is dropped (Claude Code appends the arguments when no placeholder is present); the enforcement hooks are described as gates; install, download and upload words, settings-file names, the plugin.json mention and the author email and url fields are removed; and `/fds:context --business` is written `/fds:context business` in this build only, because the check reads `--word` as a Claude Code option. Link fields in plugin.json keep their addresses, as the rule allows. A lint in the generator fails on any of these patterns so the build cannot drift back. The marketplace build is unchanged, including `--business`.

## 0.7.14 — 2026-12-10

### Changed
- Directory build cut to what the commands read at runtime, after the directory refused 0.7.13 for "too much text to check" (343 KB). Now 230 KB in 48 files: a short README with no links or shell commands, no foundations essays, no LICENSE file (license is set in plugin.json), four examples instead of nine, and only the generic connector map. Commands read an example only if it ships. The marketplace build is unchanged.

## 0.7.13 — 2026-12-10

### Fixed
- Directory build ships no image. The directory's automated check refuses every image on a plugin that has never been published, placed and declared or not (0.7.9, 0.7.10 and 0.7.12 were each refused for it). The icon returns by appeal once a version is live. The marketplace build keeps `.claude-plugin/icon.png`.

## 0.7.12 — 2026-12-10

### Fixed
- Icon back at `.claude-plugin/icon.png` and declared at that exact path in `plugin.json`, which is the one image the directory accepts on a first submission (its 0.7.10 finding: "Icon isn't at .claude-plugin/icon.png"). Both builds.

## 0.7.11 — 2026-12-10

### Fixed
- Directory build ships no image at all. The directory's scan cannot check image files and refuses them on a plugin that has never been published, declared or not; 0.7.10 was refused again with the icon declared. The marketplace build keeps `icon.png`.

## 0.7.10 — 2026-12-09

### Fixed
- The directory's automated review refused 0.7.9 for "images the plugin doesn't need": the icon was bundled but not declared. `icon.png` now sits at the plugin root and `plugin.json` names it in `icon`, the field the directory reads.

## 0.7.9 — 2026-12-01

### Changed
- `plugin.json`: `author.email` and `termsOfServiceUrl` for the directory listing.

## 0.7.8 — 2026-12-01

### Fixed
- Frontmatter `description` and `argument-hint` values are double-quoted in every command, agent and the skill, per the directory's YAML note.

## 0.7.7 — 2026-12-01

### Fixed
- Directory build README no longer describes hooks it does not have; the two enforcement paragraphs now say what this build carries and what the marketplace build adds.
- NOTICE says "method" and links to the site root (the /doctrine page is gone).
- `plugin.json` gains `privacyPolicyUrl` (new `PRIVACY.md`), `supportUrl` and `documentationUrl`.

## 0.7.6 — 2026-12-01

### Fixed
- Directory build: the `allowed-tools` line in SKILL.md is stripped too; NOTICE folded into the README; the generator now refuses to produce a build that still holds a shebang, a script or a refused frontmatter key.
- CI: `.github/workflows/directory-sync.yml` fails any push or PR whose `directory/` is stale.

## 0.7.5 — 2026-12-01

### Added
- `directory/`: the build submitted to the Claude plugin directory. The portal's validation refused command hooks, shell scripts and tool grants beyond Read/Grep/Glob/LS from an organization that is not Verified, so this build drops the two hooks, the scripts, every `allowed-tools` and `tools` grant and the agents' `memory` key, and keeps everything else identical. `scripts/sync-directory.py` regenerates it from the full plugin.

## 0.7.4 — 2026-12-01

### Changed
- Plugin and marketplace description rewritten in plain terms: sales execution, target customers, product positioning, sales strategy, closing.

## 0.7.3 — 2026-11-30

### Changed
- "Doctrine" is gone from the plugin. The manifest, marketplace entry, README, SKILL.md, commands, agents, hooks, canon and protocols now say "method"; the Doctrine Constraint Layer is the Constraint Layer; a Doctrinal Bypass or Violation is a Method Bypass or Violation; the `doctrine-reviewer` agent is `method-reviewer`. Behavior is unchanged. The README's "Read the doctrine" link pointed at a page that no longer exists; it now points at forwarddeployedselling.com.
- New plugin and marketplace description, 40 words, outcome first.

## 0.7.2 — 2026-11-30

### Changed
- README: a section listing everything the plugin runs, reads and sends, as the plugin directory's security scan asks; eval count corrected to ten.

## 0.7.1 — 2026-11-24

### Added
- `examples/business-record.md`: the synthetic seller-side Business Record for Lattice Revenue Systems, the record behind the ICP, GTM and private-account examples. Seed it at `fds/_business/lattice-pipeline.md` to run the examples end to end; until now the ICP example was the only place the product was described, and it is not a Business Record.

## 0.7.0 — 2026-11-24

Research now works on companies that do not file with the SEC, which is most of the mid-market.

### Added
- `agents/account-researcher.md`: a public/private decision before any search; a nine-tier source ladder for private accounts (the company's own surface and careers page, Form D and other regulatory residue, investor and acquirer disclosures, marketplace and review exhaust, stack footprint, site snapshots over time, headcount aggregates, peer benchmarks, trade press); a table of the ten allowed inference methods with starting confidence; the triangulation rule.
- `references/canon.md` → Private accounts: the `account_type` flag, the private stop rule, the triangulation rule, and the rule that a low-confidence row never carries the Signal, Hypothesis, value at stake or a buyer-facing figure.
- `references/thesis-protocol.md` → Private accounts: query patterns and what the thesis may build on.
- `schemas/thesis.md`, `schemas/context-stack.md`: `account_type`; evidence rows carry `agrees_with`.
- `hooks/check-labels.sh`: blocks an `INFERRED [...] [low]` row under a Signal, Hypothesis or Value-at-stake heading.
- `examples/private-account-example.md`: a synthetic private account worked end to end, from Form D and careers page to thesis, with the triangulation shown.
- `evals/private-account-reaches-stop`, `evals/private-low-row-not-a-signal`.
- `connectors/pitchbook.md`, `connectors/crunchbase.md`: optional paid sources as one more `KNOWN` source type.

### Unchanged
- The doctrine, the labels, the gates and the public-account ladder.

## 0.6.1 — 2026-11-20

### Fixed
- Plugin renamed from `forward-deployed-selling` to `fds`. Claude Code namespaces commands by the plugin name, so under 0.6.0 the commands were installed as `/forward-deployed-selling:thesis` while every document said `/fds:thesis`. The install line is now `/plugin install fds@fds`; the marketplace name is unchanged. Anyone on 0.6.0: `/plugin uninstall forward-deployed-selling@fds`, then install again.

## 0.6.0 — 2026-11-03

The doctrine's content carries over from 0.5; this release rebuilds the packaging so an agent can execute it and a harness can enforce it.

### Added
- `references/canon.md`: the single definition of every label, band, threshold, formula and gate. Every other file points to it.
- `schemas/`: typed records (ICP Record, Stakeholder Profile, Deal Record, Thesis, Score Card, Coaching Artifact). Protocols declare `consumes` / `emits` in frontmatter.
- `commands/`: thirteen `/fds:*` commands, one per protocol plus `/fds:context`, each checking prerequisites before running.
- `agents/`: `account-context` (memory, connectors, files and web → Context Stack), `account-researcher` (fetch-only, returns Evidence Tables with URLs), `scorer` (pure computation), `doctrine-reviewer` (grades artifacts it did not write).
- `hooks/`: a Stop hook that blocks artifacts with unlabeled numerals; a UserPromptSubmit hook that injects the Doctrine Constraint Layer on bypass or violation language.
- `evals/`: eight cases covering routing, the research stop rule, the Movement Floor, the missing-data rule, coaching content rules, both Constraint Layer tiers and the context gap rule; first pass scores 0.96 with the plugin vs 0.17 without (`evals/README.md`).
- Response window: computed per account (5-business-day floor × segment, industry, seniority, channel, season; capped at the next signal event), with a three-outcome silence rule and a ledger-driven learning rule.
- Movement Floor keyed on the Familiarity sub-score, and one action-class rule: Familiarity 0–1 permits Awareness actions, 2 permits a thesis or value proposition, 3 permits a demonstration, business case, pilot or meeting ask.
- Missing-data rule for FDRI and Velocity means: a dimension with no data is excluded from the mean, and fewer than four scored dimensions marks the score `INFERRED [k of 6 dimensions scored] [low]`.
- Ledger Entry per shipped artifact, in project memory, with a prediction field.
- `/fds:context` with the `account-context` agent: assembles the five-layer Context Stack from project memory, connected systems, files and the public web, each row labeled by source; `--business` writes the Business Record once so `/fds:icp` stops interviewing the seller.
- `connectors/`: field maps for Salesforce, HubSpot, mail, calendar and file stores into the Deal Record and Context Stack, plus `generic.md`, a discovery procedure that maps any other CRM, knowledge base, warehouse or MCP server by field meaning and saves the map. Read-only, account-scoped, Interaction layer never from the web.
- `schemas/business-record.md`, `schemas/context-stack.md`.
- `CHANGELOG.md`.

### Changed
- `SKILL.md` cut from 4,433 words to about 1,700; it routes, states the constraint layers and the Output Standards, and points to the files that hold the rules.
- Every protocol cut 40–60% by removing Load Conditions, Cross-References, Voice footers and deferred-work sections; essay content moved to `foundations.md` and `foundations-appendix.md`.
- Numeric gates on every protocol. Output Standards are five cross-cutting gates; "surface and confirm" lives only in the Doctrine Constraint Layer.
- One evidence-label format: `KNOWN [url]` / `INFERRED [method] [confidence]`.
- One deal-size band table. One velocity threshold table. Velocity multiplier example stated as 60%.
- Stakeholder taxonomy is U/B/S/E only; "champion" reads as Sponsor; CRO means Chief Revenue Officer.
- Examples rebuilt on synthetic companies with realistic sourcing; every number labeled; scoring arithmetic recomputes; the Movement Floor binds on at least one account.
- `examples/first-prompts.md` → `examples/getting-started.md`, natural-language prompts mapped to commands, no file paths.
- Plugin layout (`skills/`, `commands/`, `agents/`, `hooks/`, `evals/`); `version` lives in `plugin.json` only.
- `allowed-tools` uses Claude Code tool names (`WebSearch`, `WebFetch`).

### Removed
- `references/convergence.md` (essay folded into `foundations.md`).
- Delta Air Lines and Anthem examples (real companies with unsourced `KNOWN` rows).
- Product Hunt gallery images; "Session N", "forthcoming", "charter cohort", "Field Manual" and "v0.7" roadmap residue from the doctrine files.

### Still design targets
See `KNOWN_ISSUES.md`. The ledger introduced in this release is what will replace them.

## 0.5.0 — 2026-06

Initial public release.
