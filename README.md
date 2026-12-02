# reminiscor-director-contrib

Plugins for [reminiscor-director](https://github.com/reminiscor-vr/skills): each folder under `plugins/` is one plugin, with its `plugin.toml` (what it is, its commands, settings and what the computer needs) and `INSTRUCTIONS.md` (for Claude).

| Plugin | What it does |
|---|---|
| [sampler](plugins/sampler) | Music from your own samples and a score (MIDI or a JSON pattern), no AI |

## Install one

```bash
reminiscor-director plugin add reminiscor-vr/reminiscor-director-contrib/plugins/sampler
```

`--commit <sha>` pins it to a commit; without it the latest commit of the default branch is taken. Nothing of a plugin runs until you tick **Trusted** on its card on the director's plugins page.

From a clone, while working on a plugin:

```bash
reminiscor-director plugin add ./plugins/sampler
```

A folder's version is a hash of its content, so after a change the same command installs it again and the page asks for Trusted again.

## License

Apache-2.0, see [LICENSE](LICENSE).
