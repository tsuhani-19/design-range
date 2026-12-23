# Installing DesignRange

DesignRange is a single [Agent Skill](https://agentskills.io) (`skills/design-range/`) that ships inside a Claude Code plugin. You can install it in three ways. Pick one; installing the same skill twice through different routes gives Claude two copies with the same name.

| Route | Best for | Updates |
| --- | --- | --- |
| [Claude Code plugin](#1-claude-code-plugin-recommended) | Claude Code users who want managed updates | `claude plugin update` |
| [skills CLI](#2-skills-cli-skillssh) | People who use several agents, or already use `npx skills` | `npx skills update` |
| [Manual copy](#3-manual-install) | Offline machines, forks, editing the skill yourself | `git pull` or copy again |

Every command below uses the GitHub path `tsuhani-19/design-range`. Until the repository is published there, use a local path instead; each section shows how.

Requirements: Claude Code for routes 1 and 3; Node.js 18 or newer for route 2. The helper scripts in `scripts/` need Python 3.9+ (standard library only). `audit_render.mjs` needs Node 22+ and Chrome or Chromium (no npm packages); `screenshot.sh` needs Chrome or Chromium; `check_render.py` is an alternative rendered check for machines with `pip install playwright`. The skill still works without them; Claude then reviews code only and says so.

---

## 1. Claude Code plugin (recommended)

The repository is both a plugin (`.claude-plugin/plugin.json`) and a one-plugin marketplace (`.claude-plugin/marketplace.json`), both named `design-range`.

### Install inside a Claude Code session

```text
/plugin marketplace add tsuhani-19/design-range
/plugin install design-range@design-range
```

### Install from the shell

```bash
claude plugin marketplace add tsuhani-19/design-range
claude plugin install design-range@design-range                  # user scope (default)
claude plugin install design-range@design-range --scope project  # shared with the repo via .claude/settings.json
claude plugin install design-range@design-range --scope local    # this repo, only you
```

### From a local clone

```bash
git clone https://github.com/tsuhani-19/design-range.git
claude plugin marketplace add ./design-range
claude plugin install design-range@design-range
```

### Try it for one session without installing

```bash
claude --plugin-dir ./design-range
```

### The auto-load hook

The plugin includes a `UserPromptSubmit` hook (`hooks/hooks.json`). When a prompt looks like UI work ("build a landing page", "redesign the dashboard"), it adds a short reminder to load the design-range skill. It does nothing for other prompts, never blocks, and is not part of the `npx skills add` or manual routes. Run `/hooks` to see it, and `export DESIGN_RANGE_HOOK=off` to silence it.

### Use the plugin

Plugin skills are namespaced. Claude loads the skill on its own when a request involves UI design, or you can call it directly:

```text
/design-range:design-range build a pricing page for our observability product
```

If the skill does not show up, run `/reload-plugins` (or restart Claude Code) and check `/plugin` → Installed.

### Update the plugin

```bash
claude plugin marketplace update design-range
claude plugin update design-range@design-range
```

### Uninstall the plugin

```bash
claude plugin uninstall design-range@design-range
claude plugin marketplace remove design-range
```

Inside a session, `/plugin` opens the same manager with an interactive uninstall.

---

## 2. skills CLI (skills.sh)

The open-source [`skills` CLI](https://github.com/vercel-labs/skills) installs Agent Skills into the folder each agent reads. It finds `skills/design-range/SKILL.md` in this repository automatically.

### Install for Claude Code

```bash
# Into the current project: .claude/skills/design-range/
npx skills add tsuhani-19/design-range --skill design-range -a claude-code

# For your user account: ~/.claude/skills/design-range/
npx skills add tsuhani-19/design-range --skill design-range -a claude-code -g
```

Useful flags: `-l` lists the skills in a repository without installing, `-y` skips prompts, `--copy` copies files instead of symlinking.

From a local clone:

```bash
npx skills add ./design-range --skill design-range -a claude-code
```

### Use the installed skill

A skill installed this way is not namespaced:

```text
/design-range critique the dashboard in src/app/(dashboard)
```

### Update with the skills CLI

```bash
npx skills check      # shows which installed skills have updates
npx skills update
```

### Uninstall with the skills CLI

```bash
npx skills remove design-range        # project install
npx skills remove design-range -g     # global install
```

### Other agents

The skills CLI can also install into other agents' skill folders (for example `-a cursor` or `-a codex`). DesignRange is written to the Agent Skills format and contains nothing Claude-specific except the optional `/design-range` invocation, so it should load wherever that format is supported. **It has only been tested with Claude Code.** If you try another agent, please open an issue with what happened.

---

## 3. Manual install

A skill is a folder. Copy (or symlink) `skills/design-range` to where Claude Code looks for skills.

### Personal (all projects)

```bash
git clone https://github.com/tsuhani-19/design-range.git
mkdir -p ~/.claude/skills
cp -R design-range/skills/design-range ~/.claude/skills/design-range
```

### Project (committed with your repo, shared with your team)

```bash
mkdir -p .claude/skills
cp -R /path/to/design-range/skills/design-range .claude/skills/design-range
```

### Symlink (for working on the skill itself)

```bash
ln -s "$(pwd)/design-range/skills/design-range" ~/.claude/skills/design-range
```

Claude Code picks up new and edited skills while it is running. If it does not, start a new session.

### Update a manual install

```bash
cd design-range && git pull
cp -R skills/design-range/. ~/.claude/skills/design-range/   # skip if you symlinked
```

### Uninstall a manual install

```bash
rm -rf ~/.claude/skills/design-range      # personal
rm -rf .claude/skills/design-range        # project
```

---

## Check that it works

1. Start Claude Code in any project and ask: *"What skills do you have for UI design?"* DesignRange should be listed.
2. Ask for something small: *"Design a settings page for a CLI tool's web dashboard. Explore mode."* You should get three directions with different layouts and type, each with a short Design Brief, before any code.
3. Optional: check the helper scripts.

   ```bash
   python3 ~/.claude/skills/design-range/scripts/contrast.py "#1a1a1a" "#ffffff"
   python3 ~/.claude/skills/design-range/scripts/scan_design.py src/
   node ~/.claude/skills/design-range/scripts/audit_render.mjs http://localhost:3000 --shots /tmp/shots
   python3 ~/.claude/skills/design-range/scripts/check_render.py index.html
   ```

## Troubleshooting

| Symptom | Fix |
| --- | --- |
| Skill not listed | `/reload-plugins`, or a new session. Check the folder is named exactly `design-range` and contains `SKILL.md`. |
| Two DesignRange entries | You installed through two routes. Remove one (see the uninstall steps above). |
| `audit_render.mjs` exits with code 3 | No Chrome found, or Node is older than 22 (no built-in WebSocket). Set `CHROME_PATH`, or upgrade Node. The skill then reports code-only review. |
| `screenshot.sh` exits with code 3 | Chrome or Chromium was not found. Set `CHROME_PATH=/path/to/chrome`. The skill falls back to code-only review and reports that. |
| `screenshot.sh` blank in a container | Fonts may load through a proxy slowly. Raise the wait: `DR_WAIT_MS=4000`. |
| Plugin marketplace add fails | Check the repository is public and the path is `owner/repo`. For a private fork, use a local clone path. |
