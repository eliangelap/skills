# Plugin marketplace

The root skill directories remain canonical. The Codex compatibility manifest `.codex-plugin/plugin.json` lists their existing paths; no skill files are copied or moved. When adding or removing a root skill, update the manifest's `skills` array in the same commit.

Add the repository as a marketplace using its Git SSH URL and the `develop` ref, with sparse checkout disabled. In Codex CLI:

```sh
codex plugin marketplace add git@github.com:eliangelap/skills.git --ref develop
codex plugin marketplace list
codex plugin marketplace upgrade eliangelap-marketplace
```

Install `eliangelap-skills` from the marketplace in the desktop plugin directory. Refresh the marketplace after changes. Local marketplace registration does not automatically distribute plugins to ChatGPT Web.
