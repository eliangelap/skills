# Plugin marketplace

The root skill directories remain canonical. The Codex compatibility manifest `.codex-plugin/plugin.json` lists their existing paths; no skill files are copied or moved. The GitHub Actions workflow automatically synchronizes the manifest's `skills` array on pushes to `develop` and manual runs. It discovers non-hidden root directories containing a regular `SKILL.md`, excludes symlinks, sorts entries, and prepares a versioned manifest. The Publish ChatGPT plugin workflow commits the validated manifest and publishes the matching ZIP and tag when plugin inputs change. New, removed and renamed skills are reflected automatically. The workflow requires Actions to be enabled and the repository's workflow token to have permission to push to `develop`. If a concurrent push rejects the update, rerun the workflow; no force push is used.

To update or validate locally before committing:

```sh
python3 -m unittest discover -s scripts -p 'test_sync_skills.py' -v
python3 scripts/sync_skills.py
python3 scripts/sync_skills.py --check
```

Add the repository as a marketplace using its Git SSH URL and the `develop` ref, with sparse checkout disabled. In Codex CLI:

```sh
codex plugin marketplace add git@github.com:eliangelap/skills.git --ref develop
codex plugin marketplace list
codex plugin marketplace upgrade eliangelap-marketplace
```

Install `eliangelap-skills` from the marketplace in the desktop plugin directory. Refresh the marketplace after changes. Local marketplace registration does not automatically distribute plugins to ChatGPT Web.
