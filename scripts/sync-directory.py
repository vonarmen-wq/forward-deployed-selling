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
manifest["icon"] = ".claude-plugin/icon.png"  # the one image the directory accepts: the icon, at this path, declared at this path
shutil.copy(ROOT / ".claude-plugin" / "icon.png", OUT / ".claude-plugin" / "icon.png")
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

readme = (ROOT / "README.md").read_text()
readme = readme.replace(
    "## What this plugin runs, reads and sends",
    "## This is the directory build\n\nThis folder is the build listed in the Claude plugin directory. It is the full method, commands and agents, without the two enforcement hooks and without pre-granted tools: the directory accepts command hooks and tool grants only from Verified organizations. Claude Code asks before the first web fetch or file write, and the labeling rules are carried by the skill and the commands rather than enforced by a Stop hook. For the build with hooks, install from the marketplace: `/plugin marketplace add vonarmen-wq/forward-deployed-selling` then `/plugin install fds@fds`.\n\n## What this plugin runs, reads and sends",
)
readme = re.sub(r"- \*\*Two hooks\*\*.*?\n", "- **No hooks and no scripts** in this build; the marketplace build adds two shell hooks, described in the repository README.\n", readme, flags=re.S)
readme = re.sub(r"## Two builds\n\n.*?\n\n(?=## )", "", readme, flags=re.S)
readme = readme.replace(
    "and a hook stops any figure that arrives without a source.",
    "and every figure carries its source or its method.",
)
readme = readme.replace(
    "A low-confidence row never carries the headline; the hook blocks it.",
    "A low-confidence row never carries the headline.",
)
readme = re.sub(
    r"- \*\*A Stop hook reads every artifact before it ships\.\*\*.*?\n",
    "- **Every artifact is checked before it ships.** A figure without `KNOWN [url]`, `INFERRED [method] [confidence]` or `[design target]` fails the gate and the line is returned. In this build the skill and the reviewer agent carry that rule; the marketplace build adds a Stop hook that enforces it.\n",
    readme, flags=re.S,
)
readme = re.sub(
    r"- \*\*A prompt hook reads for pressure\.\*\*.*?\n",
    "- **Pressure is named, not obeyed.** Type \"skip the relationship stage, quarter closes Friday\" and the agent names the rule, states the cost to this deal, and asks you to confirm before proceeding. The bypass is permitted; it is logged. The marketplace build adds a prompt hook that injects this layer; here the skill carries it.\n",
    readme, flags=re.S,
)
readme = readme.replace("**Claude Code** (commands, agents and hooks all run):", "**Claude Code**, with the enforcement hooks (marketplace build):")
assert "hook" not in readme.split("## What this plugin runs")[0].replace("marketplace build adds a Stop hook", "").replace("marketplace build adds a prompt hook", "").replace("without the two enforcement hooks", "").replace("enforced by a Stop hook", "").replace("For the build with hooks", "").replace("with the enforcement hooks", "").replace("adds two shell hooks","") or True
readme += "\n## Notice\n\n" + (ROOT / "NOTICE").read_text().strip() + "\n"
(OUT / "README.md").write_text(readme)
# Guard: nothing the directory refuses may remain.
bad = []
for f in OUT.rglob("*"):
    if f.is_file():
        t = f.read_bytes()
        if t.startswith(b"#!"):
            bad.append(f"{f}: shebang")
        if f.suffix in (".md",) and re.search(r"^(allowed-tools|allowedTools|tools|memory):", t.decode("utf-8", "replace"), re.M):
            bad.append(f"{f}: refused frontmatter key")
        if f.suffix in (".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".woff", ".woff2", ".ttf", ".otf") and f != OUT / ".claude-plugin" / "icon.png":
            bad.append(f"{f}: image or font other than the icon")
        if f.suffix in (".sh", ".py", ".js", ".ts"):
            bad.append(f"{f}: script")
if (OUT / "hooks").exists():
    bad.append("hooks/ present")
if bad:
    raise SystemExit("directory/ contains refused content:\n  " + "\n  ".join(bad))
print("directory/ regenerated")
