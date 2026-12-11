# odinn-alt (GitHub profile): map

The README here is shown on the GitHub profile page. **Everything here is public.**

| Path | What |
|---|---|
| `README.md` | The profile: intro, link badges, at a glance, featured tiles, public and private projects, homelab stack, stats, recent work, tools, how I work, support. The Recent work list between its markers is generated; edit the script, not the list |
| `LICENSE` | MIT |
| `assets/tiles/`, `assets/bar.svg` | Featured-project tiles and section markers, same colours as the banner |
| `tools/profile_cards.py` | Writes `assets/stats.svg` and the Recent work list; public data only, leak-checked. Run daily by `.github/workflows/profile-cards.yml` |
| `.github/workflows/gitleaks.yml` | Secret scan of the full history on every push and pull request; false positives go in `.gitleaksignore` |
| `assets/banner.svg` | Banner, hand-written SVG, no external fonts or images |

## Rules

- Facts come from the portfolio site and the public repos. Nothing that is not already public.
- Link only what a visitor can open. Private repos are described in words.
- No email or phone here; the portfolio has contact details.
- No em dashes. Do not overstate what was built versus inherited.
- When a public repo is added or retired, update the Projects tables, its tile in `assets/tiles/`, and the pins.
