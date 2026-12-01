# Privacy

Forward Deployed Selling runs inside Claude Code on your machine. It collects nothing and sends nothing to its author.

- The plugin has no server, no telemetry and no analytics. Its author does not receive installs, usage, prompts, accounts or outputs.
- The research agent reads public web pages for the account you name, through Claude Code's own WebSearch and WebFetch tools, under Claude Code's settings and your Anthropic account's terms.
- The context agent reads the CRMs, mailboxes, calendars and file stores you have connected to Claude Code yourself, read-only, scoped to the one account you name. The plugin stores no credentials and connects nothing on its own.
- Every record the plugin writes is a Markdown file under `fds/` in the project you run it in, on your machine or in your repository. You own it, you can read it, and deleting the folder deletes everything.
- The marketplace build adds two shell hooks that read the hook input and the session transcript path Claude Code hands them; they write nothing and open no network connection. The directory build has no hooks.

Questions: open an issue at https://github.com/vonarmen-wq/forward-deployed-selling/issues.
