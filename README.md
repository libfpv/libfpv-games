# libfpv-games
All the games supported by libfpv. Both official and community libfpv integrations.

## How it works

- `assets/community.json` — community integrations (also consumed by the libfpv website).
- `templates/GAMES.md` — the page template; official integrations are written in it directly, community rows replace `{{COMMUNITY_INTEGRATIONS}}`.
- `scripts/build.py` — renders the template into `dist/GAMES.md` (`python3 scripts/build.py`).

On every push to `main`, GitHub Actions rebuilds the page and uploads `GAMES.md` and `community.json` to the [`latest` release](https://github.com/libfpv/libfpv-games/releases/latest):

- https://github.com/libfpv/libfpv-games/releases/latest/download/GAMES.md
- https://github.com/libfpv/libfpv-games/releases/latest/download/community.json
