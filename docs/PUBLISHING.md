# Publishing DesignRange

None of these steps have been carried out. The project exists only as a local git repository until the owner decides to publish. Each step below is outward-facing; run it yourself when ready.

The manifests and docs already use `tsuhani-19/design-range` as the GitHub path. If you publish under a different owner or name, update these first:

- `.claude-plugin/plugin.json` (`homepage`, `repository`, `author.url`)
- `skills/design-range/SKILL.md` (`metadata.homepage`)
- `README.md` and `docs/INSTALLATION.md` (install commands)

`grep -rn "tsuhani-19" .` lists every occurrence.

## 1. Final local check

```bash
./tests/run_all.sh
claude plugin validate . --strict
git status          # should be clean
```

## 2. Create the GitHub repository and push

With the GitHub CLI:

```bash
gh repo create tsuhani-19/design-range --public --source . --remote origin \
  --description "Give AI agents a better design vocabulary. An Agent Skill for Claude Code."
git push -u origin main
```

Or create an empty public repository on github.com (no README, licence or .gitignore, since they already exist) and:

```bash
git remote add origin https://github.com/tsuhani-19/design-range.git
git push -u origin main
```

Suggested repository topics: `agent-skills`, `claude-code`, `claude-code-plugin`, `design-system`, `ui-design`, `frontend`.

## 3. Tag the release

The version lives in `.claude-plugin/plugin.json` and `SKILL.md` metadata; keep them equal (the validator checks this).

```bash
git tag -a v1.0.0 -m "DesignRange 1.0.0"
git push origin v1.0.0
gh release create v1.0.0 --title "DesignRange 1.0.0" --notes-file docs/TESTING.md
```

## 4. Check the install routes against the published repo

Do this from a different directory, ideally a fresh shell:

```bash
claude plugin marketplace add tsuhani-19/design-range
claude plugin install design-range@design-range
npx skills add tsuhani-19/design-range --list
```

Then remove both again (see [INSTALLATION.md](INSTALLATION.md)).

## 5. Listings (optional)

- **skills.sh.** There is no submission form. The directory lists skills from public GitHub repositories as people install them with `npx skills add`; the leaderboard is ordered by anonymous install counts. Nothing to do beyond publishing the repository.
- **Claude Code plugin directories.** Anyone can install from this repository's own marketplace. Anthropic's official marketplace and community directories have their own submission processes; read their current requirements before submitting.
- **Agent Skills.** The format is documented at [agentskills.io](https://agentskills.io). No registration is needed.

## 6. Releasing an update

1. Bump the version in `.claude-plugin/plugin.json` and `SKILL.md` metadata.
2. Run `./tests/run_all.sh`.
3. Commit, tag, push.

Users get it with `claude plugin update design-range@design-range` (after `claude plugin marketplace update design-range`) or `npx skills update`.
