#!/usr/bin/env python3
"""Regenerate directory/ (the Claude plugin directory variant) from the full plugin.

The directory accepts command hooks, shell scripts and tool grants beyond
Read/Grep/Glob/LS only from Verified organizations. This variant drops the two
hooks, the scripts, every allowed-tools and tools grant, and the memory key, and
keeps everything else byte-identical. Run from the repository root after any
change to skills/, commands/, agents/, README.md, LICENSE or NOTICE.
"""
import json, re, shutil, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "directory"

def strip_frontmatter_keys(text, keys):
    if not text.startswith("---\n"):
        return text
    head, _, body = text[4:].partition("\n---\n")
    kept = []
    skip = False
    for line in head.splitlines():
        if re.match(r"^[A-Za-z_-]+:", line):
            key = line.split(":", 1)[0].strip()
            skip = key in keys
        if not skip:
            kept.append(line)
    return "---\n" + "\n".join(kept) + "\n---\n" + body

if OUT.exists():
    shutil.rmtree(OUT)
(OUT / ".claude-plugin").mkdir(parents=True)

manifest = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text())
manifest["description"] = manifest["description"].replace("two hooks, ", "")
manifest.pop("icon", None)  # the directory refuses every image on a plugin that has never been published (refused 0.7.9, 0.7.10 and 0.7.12); add the icon by appeal once a version is live
(OUT / ".claude-plugin" / "plugin.json").write_text(json.dumps(manifest, indent=2) + "\n")

shutil.copytree(ROOT / "skills", OUT / "skills")
skill = OUT / "skills" / "forward-deployed-selling" / "SKILL.md"
s = skill.read_text()
s = s.replace(
    "The UserPromptSubmit hook detects bypass language and injects this layer.",
    "In the marketplace install a UserPromptSubmit hook injects this layer; in this directory install there are no hooks, so apply the three tiers yourself on every operator instruction.",
)
s = strip_frontmatter_keys(s, {"allowed-tools", "allowedTools"})
skill.write_text(s)
for f in (OUT / "skills").rglob("*.md"):
    f.write_text(strip_frontmatter_keys(f.read_text(), {"allowed-tools", "allowedTools", "tools", "memory"}))

for folder, keys in (("commands", {"allowed-tools", "allowedTools"}), ("agents", {"tools", "memory"})):
    (OUT / folder).mkdir()
    for f in sorted((ROOT / folder).glob("*.md")):
        (OUT / folder / f.name).write_text(strip_frontmatter_keys(f.read_text(), keys))

shutil.copy(ROOT / "LICENSE", OUT / "LICENSE")

readme = """# Forward Deployed Selling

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
"""
(OUT / "README.md").write_text(readme)

# 2. the directory build carries only what the commands read at runtime
import os
for name in ("foundations.md", "foundations-appendix.md"):
    (OUT / "skills" / "forward-deployed-selling" / name).unlink()
keep_examples = {"getting-started.md", "business-record.md", "icp-definition.md", "private-account-example.md"}
for f in (OUT / "skills" / "forward-deployed-selling" / "examples").iterdir():
    if f.name not in keep_examples:
        f.unlink()
keep_connectors = {"README.md", "generic.md"}
for f in (OUT / "skills" / "forward-deployed-selling" / "connectors").iterdir():
    if f.name not in keep_connectors:
        f.unlink()
(OUT / "LICENSE").unlink()  # license is set in plugin.json; the file is the marketplace build's

# 3. commands read an example only if it ships; SKILL.md routing matches
for f in (OUT / "commands").glob("*.md"):
    t = f.read_text()
    t = re.sub(r"Read `\$\{CLAUDE_PLUGIN_ROOT\}/skills/forward-deployed-selling/examples/([a-z-]+\.md)(?: \(([^)]*)\))?`",
               lambda m: "If it is present, read `${CLAUDE_PLUGIN_ROOT}/skills/forward-deployed-selling/examples/" + m.group(1) + "`" + (" (" + m.group(2) + ")" if m.group(2) else ""), t)
    f.write_text(t)
t = skill.read_text()
t = t.replace("| `examples/*.md` | Producing an artifact of the same kind; read the matching example first |",
              "| `examples/*.md` | Producing an artifact of the same kind; read the matching example first if it ships in this build (the directory build carries four) |")
t = re.sub(r"\| `foundations\.md` \|[^\n]*\n", "", t)
skill.write_text(t)
c = (OUT / "skills" / "forward-deployed-selling" / "connectors" / "README.md").read_text()
c += "\nThe directory build ships only `generic.md`; the named maps above are in the repository's marketplace build. `generic.md` discovers any of those sources by what their fields mean.\n"
(OUT / "skills" / "forward-deployed-selling" / "connectors" / "README.md").write_text(c)

# Guard: nothing the directory refuses may remain.
bad = []
for f in OUT.rglob("*"):
    if f.is_file():
        t = f.read_bytes()
        if t.startswith(b"#!"):
            bad.append(f"{f}: shebang")
        if f.suffix in (".md",) and re.search(r"^(allowed-tools|allowedTools|tools|memory):", t.decode("utf-8", "replace"), re.M):
            bad.append(f"{f}: refused frontmatter key")
        if f.suffix in (".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".woff", ".woff2", ".ttf", ".otf"):
            bad.append(f"{f}: image or font")
        if f.suffix in (".sh", ".py", ".js", ".ts"):
            bad.append(f"{f}: script")
if (OUT / "hooks").exists():
    bad.append("hooks/ present")
if bad:
    raise SystemExit("directory/ contains refused content:\n  " + "\n  ".join(bad))
print("directory/ regenerated")
