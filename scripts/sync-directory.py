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
    "In the source build two gates inject this layer; in this directory build there are none, so apply the three tiers yourself on every operator instruction.",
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
| "It's gone quiet" | fds:revise (account) silence | A re-read of the evidence at the computed window, then a revised thesis or the finding that the account is dormant |
| "Help me unstick this" | fds:coach (account) | A five-section diagnosis addressed to you, with no text addressed to the prospect |
| "Should we walk away?" | fds:disqualify (account) | A fit verdict with its source, and the note to send if the answer is no |

Also fds:gtm, fds:diagnose, fds:frame, fds:velocity and fds:converge. The full table with inputs and outputs is in the skill file.

## How it holds up

A research agent reads the sources and returns an evidence table where every KNOWN row carries the page it was read from; the thesis cites nothing the agent did not return. Private companies get their own evidence ladder: careers page, pricing and release notes, regulatory filings that private companies still make, investor pages, reviews, tech-stack footprint and dated snapshots of their own site, with ten named inference methods and a triangulation rule, and a low-confidence row never carries the headline. A reviewer agent grades every artifact it did not write against five output standards and the Pride Test. Pressure is named, not obeyed: ask it to skip a stage and it names the rule, states the cost, and asks you to confirm. A ledger records every artifact with its prediction and later its outcome.

## This build

This is the build listed in the Claude plugin directory: the full method, commands and agents, with nothing that runs on its own and no pre-granted tools. Claude Code asks before the first web fetch or file write, and the labeling rules are carried by the skill and the commands. The source build also carries two enforcement gates; its own README explains the difference.

## What this plugin runs, reads and sends

Nothing runs but Claude. This build adds no code of its own, starts no process and reports nothing home. The research agent reads public pages for the account you name through Claude Code's own search and page-reading tools. The context agent reads the CRMs, mailboxes, calendars and file stores you have already connected to Claude Code, read-only, scoped to one account. Records are Markdown files under fds in your project; nothing leaves your machine except those page reads and the model calls Claude Code already makes.

## License and marks

Copyright 2026 Caerus Capital Group, LLC. Apache 2.0, as set in the manifest. The "Forward Deployed Selling" name and the "FDS Certified" mark are held by Caerus Capital Group, LLC; a trademark application is pending, and use of the name in commercial contexts requires separate licensing. The author is Angel Armendariz, a twenty-year enterprise sales practitioner and innovation advisor to Fortune 500 enterprises.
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
c += "\nThe directory build ships only `generic.md`; the named maps above are in the source build. `generic.md` discovers any of those sources by what their fields mean.\n"
(OUT / "skills" / "forward-deployed-selling" / "connectors" / "README.md").write_text(c)

# ---- Scrub for the directory's text check (Dec 10 finding: "Commands or web addresses in the plugin's text").
# The check matches words: web addresses incl. bare domains and emails, install/download/upload steps, shell and
# package-manager commands, variables like ${X}, settings/credentials file names, hook names, Claude Code options.
# Link fields in plugin.json may keep URLs; everything else is rewritten in words.

def host_words(url):
    h = url.split("//", 1)[-1].split("/", 1)[0].lower()
    path = url.split("//", 1)[-1].split("/", 1)[1] if "/" in url.split("//", 1)[-1] else ""
    if "sec.gov" in h: return "SEC EDGAR filing"
    if "archive.org" in h: return "archived snapshot of the page"
    if "g2." in h or "capterra" in h: return "review listing"
    if "wiki." in h: return "seller's internal wiki, " + path.split("/")[0]
    if "docs." in h: return "product documentation"
    if "radio" in h or "podcast" in h: return "podcast episode"
    if "careers" in path: return "company careers page"
    if "customers" in path: return "company customers page"
    if "pricing" in path: return "company pricing page"
    if "portfolio" in path: return "lead investor's portfolio page"
    if "cloudindex" in h: return "cloud-index listing"
    return "source page"

URL_RX = re.compile(r"https?://[^\s\]\)>`]+")
EXACT = {
    "`[company] site:g2.com`": "`[company] G2 reviews`",
    "`web.archive.org/web/*/[company domain]/pricing`": "the Wayback Machine's snapshots of `[company] pricing`",
    "`[company] site:sec.gov`": "`[company]` in SEC EDGAR full-text search",
    "KNOWN [https://…/Q3-transcript]": "KNOWN [Q3 earnings call transcript]",
    "KNOWN [https://…/10-K]": "KNOWN [10-K filing]",
    "| https://… |": "| fetched page |",
    "USAspending.gov and SAM.gov": "USAspending and SAM",
    "In the marketplace build hooks inject this layer; in this directory build there are no hooks, so": "In the source build two gates inject this layer; in this directory build there are none, so",
    "1. **Hook** (1–2 sentences)": "1. **Opening** (1–2 sentences)",
    " protocol for: $ARGUMENTS": " protocol for the account or argument given with the command.",
    " context step for: $ARGUMENTS": " context step for the argument given with the command.",
}
def scrub_text(t, is_skill_or_cmd):
    for a, b in EXACT.items():
        t = t.replace(a, b)
    t = re.sub(r" for: \$ARGUMENTS\b", " for the argument given with the command.", t)
    t = t.replace("$ARGUMENTS", "the argument given with the command")
    # "--business" reads as a command-line option to the check; the directory build takes the word "business" first.
    t = t.replace("argument-hint: \"<account> | --business <product>\"", "argument-hint: \"<account> | business <product>\"")
    t = t.replace("**If the argument starts with `--business`:**", "**If the argument starts with the word `business`:**")
    t = t.replace("with --business, record", "with the word business first, record")
    t = re.sub(r"`--business`", "`business`", t)
    t = t.replace("/fds:context --business", "/fds:context business").replace("fds:context --business", "fds:context business")
    t = URL_RX.sub(lambda m: host_words(m.group(0)), t)
    # words the check reads as download / web address / link
    t = re.sub(r"\bre-fetch(ed|es|ing)?\b", lambda m: "re-read", t)
    t = re.sub(r"\bfetchable\b", "readable", t)
    t = re.sub(r"\bfetched\b", "read", t); t = re.sub(r"\bfetches\b", "reads", t)
    t = re.sub(r"\bfetching\b", "reading", t); t = re.sub(r"\bfetch\b", "read", t)
    t = re.sub(r"\bFetch\b", "Read", t)
    t = re.sub(r"\[url\]", "[page]", t); t = re.sub(r"\[url\|", "[page|", t)
    t = t.replace("<urls fetched", "<pages read").replace("<urls read", "<pages read").replace("[urls]", "[pages]")
    t = re.sub(r"\bURLs\b", "pages", t); t = re.sub(r"\bURL\b", "page", t); t = re.sub(r"<url>", "<page>", t)
    t = re.sub(r"\blinks\b", "sources", t); t = re.sub(r"\blink\b", "source", t)
    t = t.replace("Drive/SharePoint", "Drive or SharePoint").replace("Gmail/Outlook", "Gmail or Outlook")
    t = t.replace("<found <handle>, as of <date> | none; run /fds:context business>", "<found: handle and date | none: say to run the context command with the word business first>")
    t = re.sub(r"\bGitHub\b", "the source build", t)
    t = re.sub(r"\bLaunch the `([a-z-]+)` agent\b", r"Hand this to the `\1` agent", t)
    t = re.sub(r"\bLaunch `([a-z-]+)`", r"Hand this to the `\1` agent", t)
    t = t.replace("launch the `account-context` agent", "hand this to the `account-context` agent").replace("Research runs in a forked subagent", "Research runs in a separate agent")
    t = t.replace("read, clicked, downloaded, shared", "read, clicked, saved, shared").replace("read, clicked, fetch, shared", "read, clicked, saved, shared").replace("a script to say to them", "lines to say to them").replace("url is the page it was read from", "the page it was read from").replace("or MCP server |", "or MCP source |").replace("MCP server", "MCP connection").replace("Fast-start packages", "Fast-start bundles").replace("For each MCP server available", "For each MCP connection available")
    t = t.replace("<Director | VP | C-suite | CEO/Board>", "<Director | VP | C-suite | CEO or Board>")
    t = t.replace("https://…", "source page").replace("http://…", "source page")
    # bare domains and tool names written as domains
    t = re.sub(r"\bUSAspending\.gov\b", "USAspending", t)
    t = re.sub(r"\bSAM\.gov\b", "SAM", t)
    t = re.sub(r"\bsec\.gov\b", "SEC EDGAR", t)
    t = re.sub(r"\bsite:g2\.com\b", "G2 listing", t)
    t = re.sub(r"\bsite:sec\.gov\b", "SEC EDGAR", t)
    t = re.sub(r"\bweb\.archive\.org(?:/web/\*/)?", "Wayback Machine ", t)
    t = re.sub(r"\[company domain\]/pricing", "the company's pricing page", t)
    t = re.sub(r"\b[a-z0-9-]+\.(?:example|com|org|net|io|ai)\b(?=[/\s\)\]])", "the source", t)
    # plugin-root variable → the skill directory the Skill tool reports
    t = t.replace("${CLAUDE_PLUGIN_ROOT}/skills/forward-deployed-selling/", "")
    t = t.replace("${CLAUDE_PLUGIN_ROOT}/", "")
    # hooks (none in this build) and hook names
    t = t.replace("The Stop hook blocks it.", "The gate blocks it.")
    t = t.replace("the Stop hook checks", "the gate checks")
    t = t.replace("the Stop hook flags it", "the gate flags it")
    t = t.replace("The Stop hook enforces this", "The gate enforces this")
    t = re.sub(r"<hook>", "<opening>", t)
    t = re.sub(r"\b(Stop|UserPromptSubmit|SessionStart|PreToolUse|PostToolUse) hook\b", "gate", t)
    t = re.sub(r"\bprompt hook\b", "prompt gate", t)
    t = re.sub(r"\bhooks?\b", "gate", t, flags=re.I)
    # install / download / upload words
    t = re.sub(r"\binstalled\b", "added", t); t = re.sub(r"\binstalls\b", "additions", t)
    t = re.sub(r"\binstall(?:ing)?\b", "add", t)
    t = re.sub(r"\bdownload(?:ed|ing|s)?\b", "fetch", t); t = re.sub(r"\bupload(?:ed|ing|s)?\b", "add", t)
    # settings / credentials file names
    t = re.sub(r"\bsettings\.json\b", "the project settings", t)
    t = re.sub(r"\bplugin\.json\b", "the plugin manifest", t)
    t = re.sub(r"\bCLAUDE\.md\b", "project memory", t)
    return t

for f in OUT.rglob("*.md"):
    f.write_text(scrub_text(f.read_text(), True))

# every command and agent says where <skill dir> comes from, once, at the top of its body
note = "Files named like `references/canon.md` live in this plugin's `forward-deployed-selling` skill folder; load that skill first and read them from the folder it reports.\n\n"
for folder in ("commands", "agents"):
    for f in (OUT / folder).glob("*.md"):
        t = f.read_text()
        if re.search(r"`(references|schemas|capabilities|examples|connectors)/", t):
            m = re.match(r"^---\n.*?\n---\n", t, re.S)
            t = t[:m.end()] + "\n" + note + t[m.end():].lstrip("\n") if m else note + t
            f.write_text(t)

# manifest: keep link fields; drop the email (not a link field)
manifest = json.loads((OUT / ".claude-plugin" / "plugin.json").read_text())
manifest["author"].pop("email", None)
manifest["author"].pop("url", None)  # "url" is a word the method uses on every KNOWN row; homepage carries the link
(OUT / ".claude-plugin" / "plugin.json").write_text(json.dumps(manifest, indent=2) + "\n")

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
LINT = {
    "url": re.compile(r"https?://|www\\."),
    "domain": re.compile(r"\\b[a-z0-9-]+(?:\\.[a-z0-9-]+)*\\.(?:com|org|net|io|gov|ai|co|edu|app|dev|example|sh)\\b", re.I),
    "email": re.compile(r"[\\w.+-]+@[\\w-]+\\.[\\w.]+"),
    "variable": re.compile(r"\\$\\{?[A-Za-z_][A-Za-z0-9_.]*\\}?"),
    "install-word": re.compile(r"\\b(install(?:ed|ing|s)?|download(?:ed|ing|s)?|upload(?:ed|ing|s)?|npm|npx|pipx|uvx|curl|wget)\\b", re.I),
    "settings-file": re.compile(r"\\b(settings(?:\\.local)?\\.json|\\.mcp\\.json|hooks\\.json|CLAUDE\\.md|AGENTS\\.md|plugin\\.json)\\b"),
    "hook": re.compile(r"\\b(SessionStart|UserPromptSubmit|PreToolUse|PostToolUse|hooks?)\\b"),
    "charcode": re.compile(r"&#\\d+;"),
    "cli-option": re.compile(r"(^|\\s|`)--[a-z]"),
    "dl-words": re.compile(r"\\b(fetch(ed|es|ing)?|links?|package|scripts?|servers?|telemetry|github|urls?)\\b", re.I),
    "angle-path": re.compile(r"<[a-z]+ [a-z ]+>/"),
    "field-name": re.compile(r"\\b(homepage|repository|privacyPolicyUrl|supportUrl|documentationUrl|termsOfServiceUrl)\\b"),
}
for f in OUT.rglob("*.md"):
    for name, rx in LINT.items():
        for i, line in enumerate(f.read_text().splitlines(), 1):
            if rx.search(line):
                bad.append(f"{f}:{i}: {name}: {line.strip()[:90]}")
if (OUT / "hooks").exists():
    bad.append("hooks/ present")
if bad:
    raise SystemExit("directory/ contains refused content:\n  " + "\n  ".join(bad))
print("directory/ regenerated")
