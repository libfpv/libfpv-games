# libfpv-games
All the games supported by [libfpv](https://github.com/hammerill/libfpv). Both official and community libfpv mods.

## How it works

- `assets/community.json` — community integrations (also consumed by the libfpv website).
- `templates/GAMES.md` — the release text template; official integrations are written in it directly, community rows replace `{{COMMUNITY_INTEGRATIONS}}`.
- `scripts/build.py` — renders the template into `dist/GAMES.md` for local preview (`python3 scripts/build.py`).

On every push to `main`, GitHub Actions renders the list as the text of the [`latest` release](https://github.com/libfpv/libfpv-games/releases/latest) and attaches `community.json` to it:

- https://github.com/libfpv/libfpv-games/releases/latest/download/community.json
