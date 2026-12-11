<img src="assets/banner.svg" alt="Odinn W. McLoughlin: logistics and supply chain tech, and the systems I build" width="100%">

I run sales and marketing for a bonded-warehouse and cross-border 3PL in Buffalo, and I build
the software that runs it. On my own time I built [CBLEsim](https://cblesim.com), an exam
platform for the U.S. Customs Broker License, and I run a homelab with a private AI stack.
Most of what I build, I build with AI agents, and I keep the method written down.

[![Portfolio](https://img.shields.io/badge/Portfolio-odinn--alt.github.io-e8a33d?style=for-the-badge&labelColor=0f1722)](https://odinn-alt.github.io)
[![CBLEsim](https://img.shields.io/badge/CBLEsim-live_site-e8a33d?style=for-the-badge&labelColor=0f1722)](https://cblesim.com)
[![LinkedIn](https://img.shields.io/badge/-LinkedIn-0f1722?style=for-the-badge&logo=linkedin&logoColor=e8a33d)](https://www.linkedin.com/in/odinn-mcloughlin-423668271/)
[![Mastodon](https://img.shields.io/badge/-Mastodon-0f1722?style=for-the-badge&logo=mastodon&logoColor=e8a33d)](https://mastodon.social/@odinnalt)
[![Ko-fi](https://img.shields.io/badge/Ko--fi-Support_CBLEsim-e8a33d?style=for-the-badge&logo=kofi&logoColor=e8a33d&labelColor=0f1722)](https://ko-fi.com/cblesim)

**Jump to:** [At a glance](#at-a-glance) · [Projects](#projects) · [Homelab stack](#homelab-stack) ·
[GitHub stats](#github-stats) · [Recent work](#recent-work) · [Tools](#tools-i-use) ·
[How I work](#how-i-work) · [Support](#support)

## <img src="assets/bar.svg" height="22" alt=""> At a glance

| Area | What |
|---|---|
| **Day job** | Sales and marketing coordinator at NEXgistics. I also build its CRM and pricing tools, outbound and nurture automation, content system and the server they run on, and I maintain its warehouse integrations |
| **Own product** | CBLEsim: every released CBP exam, the 19 CFR and HTSUS it is graded against, a timed mock that behaves like the real exam. Founder and sole engineer since June 2026 |
| **At home** | A Proxmox server running the house on ZFS, and local models on a gaming PC with an agent that opens pull requests |
| **Hobbies** | Resin miniatures, with a print log analysed like an experiment, and Roblox games |
| **Education** | M.A. Communication, University at Buffalo |

## <img src="assets/bar.svg" height="22" alt=""> Projects

### Featured

<a href="https://github.com/odinn-alt/workspace-system"><img src="assets/tiles/workspace-system.svg" width="48%" alt="workspace-system: how I organize every project for AI agents"></a>
<a href="https://github.com/odinn-alt/homelab"><img src="assets/tiles/homelab.svg" width="48%" alt="homelab: one quiet tower running the house"></a>
<a href="https://github.com/odinn-alt/local-ai-stack"><img src="assets/tiles/local-ai-stack.svg" width="48%" alt="local-ai-stack: self-hosted AI at home"></a>
<a href="https://github.com/odinn-alt/resin-print-pipeline"><img src="assets/tiles/resin-print-pipeline.svg" width="48%" alt="resin-print-pipeline: resin miniatures where nothing is assumed"></a>
<a href="https://cblesim.com"><img src="assets/tiles/cblesim.svg" width="48%" alt="CBLEsim: study platform for the U.S. Customs Broker License Exam"></a>
<a href="https://odinn-alt.github.io"><img src="assets/tiles/portfolio.svg" width="48%" alt="Portfolio"></a>

### Public

Each one has a README, a build-from-zero walkthrough with a check after every step, a parts
list, a six-page wiki (history, architecture, decisions and lessons, runbook, metrics), a monthly
worklog, and a secret scan on every push.

| Project | What it is | Highlights |
|---|---|---|
| [**workspace-system**](https://github.com/odinn-alt/workspace-system) | How I organize every project so an agent can start from the files alone | A partitioned memory hub, `AGENTS.md` maps, folder contracts, and Python checks that catch maps drifting. Builds on [ICM](https://github.com/RinDig/icm-architect) |
| [**homelab**](https://github.com/odinn-alt/homelab) | One quiet tower running the house: storage, media, photos, DNS, VPN, monitoring, home automation, AI | Proxmox 9, ZFS RAIDZ1 on 3 × 18 TB, services in LXC, Intel Quick Sync transcoding, nightly backups, WireGuard as the only way in |
| [**local-ai-stack**](https://github.com/odinn-alt/local-ai-stack) | Self-hosted AI: local models, a chat app for the house, and an agent that writes code | Ollama on an RTX 5070 Ti, Open WebUI with private search, a Hermes agent whose code goes through a builder, breaker and reviewer committee before a pull request |
| [**resin-print-pipeline**](https://github.com/odinn-alt/resin-print-pipeline) | Resin miniature printing where nothing is assumed | Settings read back from the sliced file's bytes, an island check on the layer images, an append-only log shared by two AI agents |

### Private

Source is private; the descriptions are here so the work is visible.

| Project | What it is | Stack |
|---|---|---|
| **CBLEsim** ([live site](https://cblesim.com)) | Study platform for the U.S. Customs Broker License Exam: question bank with official citations, full-text 19 CFR and HTSUS readers, timed mock exam, spaced repetition, community forum | Python, React and TypeScript, SQLite, self-hosted |
| **EVE Trader** | A pre-registered strategy lab: strategies are written down before they are tested, compete in a daily arena, and the survivors paper-trade through Alpaca. Run day to day by a Claude operator under a written charter | Python, scheduled tasks, Alpaca paper API |
| **Warline** | A 50 versus 50 modern squad war game for Roblox, with a Skirmish mode, progression and a Blender art pipeline | Luau, Rojo, Blender |
| **Wave Rush** | A surfing endless runner for Roblox | Luau, Rojo |
| **Prospector** | Job discovery desktop app: scans job boards, vets listings with AI, drafts tailored cover letters | Python, AI |

## <img src="assets/bar.svg" height="22" alt=""> Homelab stack

Exact models, the reasons and what was turned down are in each repo's parts list.

| Layer | What runs it |
|---|---|
| **Server** | Intel i5-12400 (UHD 730 for transcoding), 32 GB DDR4, Fractal Node 804, Corsair RM650e, CyberPower UPS ([parts](https://github.com/odinn-alt/homelab/blob/main/docs/parts.md)) |
| **Storage** | ZFS RAIDZ1 on 3 × WD Ultrastar HC550 18 TB, about 32 TB usable, nightly backups of every guest |
| **Platform** | Proxmox VE 9, one service per LXC container, Docker inside where it helps |
| **Services** | Pi-hole, Samba, Jellyfin, Immich, Audiobookshelf, Home Assistant, Uptime Kuma with ntfy alerts, a Valheim server |
| **Remote access** | WireGuard, the only way in from outside |
| **AI** | RTX 5070 Ti 16 GB and Ryzen 7 9700X on the gaming PC, Ollama, Qwen 4 35B-A3B as the default, Open WebUI and a Hermes agent on the server ([parts](https://github.com/odinn-alt/local-ai-stack/blob/main/docs/parts.md)) |
| **Printing** | ELEGOO Mars 5, Mercury Plus V2 wash and cure, Lychee Slicer, Blender, TRELLIS.2 in ComfyUI for image-to-3D ([parts](https://github.com/odinn-alt/resin-print-pipeline/blob/main/docs/parts.md)) |
| **Game dev** | Roblox Studio, Rojo, Luau, Blender |

## <img src="assets/bar.svg" height="22" alt=""> GitHub stats

<img src="assets/stats.svg" width="100%" alt="GitHub stats: contributions, pull requests, public repos, languages">

<sub>Made once a day by [a GitHub Action in this repo](.github/workflows/profile-cards.yml) and
committed here. Nothing is fetched from a stats service when you open this page.</sub>

## <img src="assets/bar.svg" height="22" alt=""> Recent work

Newest entries from the public repos' worklogs, refreshed daily.

<!-- recent-work:start -->
- **2026-12-11** · Licenses and repo sidebar · [workspace-system](https://github.com/odinn-alt/workspace-system/blob/HEAD/docs/worklog/2026-12.md), [resin-print-pipeline](https://github.com/odinn-alt/resin-print-pipeline/blob/HEAD/docs/worklog/2026-12.md), [local-ai-stack](https://github.com/odinn-alt/local-ai-stack/blob/HEAD/docs/worklog/2026-12.md), [homelab](https://github.com/odinn-alt/homelab/blob/HEAD/docs/worklog/2026-12.md)
- **2026-12-10** · Automatic secret scan · [workspace-system](https://github.com/odinn-alt/workspace-system/blob/HEAD/docs/worklog/2026-12.md), [resin-print-pipeline](https://github.com/odinn-alt/resin-print-pipeline/blob/HEAD/docs/worklog/2026-12.md), [local-ai-stack](https://github.com/odinn-alt/local-ai-stack/blob/HEAD/docs/worklog/2026-12.md), [homelab](https://github.com/odinn-alt/homelab/blob/HEAD/docs/worklog/2026-12.md)
- **2026-12-10** · History reset · [local-ai-stack](https://github.com/odinn-alt/local-ai-stack/blob/HEAD/docs/worklog/2026-12.md), [homelab](https://github.com/odinn-alt/homelab/blob/HEAD/docs/worklog/2026-12.md)
- **2026-12-09** · Public repo cut back to the approach · [local-ai-stack](https://github.com/odinn-alt/local-ai-stack/blob/HEAD/docs/worklog/2026-12.md), [homelab](https://github.com/odinn-alt/homelab/blob/HEAD/docs/worklog/2026-12.md)
- **2026-12-09** · Parts list · [local-ai-stack](https://github.com/odinn-alt/local-ai-stack/blob/HEAD/docs/worklog/2026-12.md), [homelab](https://github.com/odinn-alt/homelab/blob/HEAD/docs/worklog/2026-12.md)
- **2026-12-08** · Repo created and published · [workspace-system](https://github.com/odinn-alt/workspace-system/blob/HEAD/docs/worklog/2026-12.md)
- **2026-12-08** · Public repo created · [resin-print-pipeline](https://github.com/odinn-alt/resin-print-pipeline/blob/HEAD/docs/worklog/2026-12.md)
- **2026-12-08** · Public showcase repo created · [local-ai-stack](https://github.com/odinn-alt/local-ai-stack/blob/HEAD/docs/worklog/2026-12.md), [homelab](https://github.com/odinn-alt/homelab/blob/HEAD/docs/worklog/2026-12.md)
<!-- recent-work:end -->

## <img src="assets/bar.svg" height="22" alt=""> Tools I use

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)
![Next.js](https://img.shields.io/badge/Next.js-000000?style=flat-square&logo=nextdotjs&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![Luau](https://img.shields.io/badge/Luau-00A2FF?style=flat-square&logo=roblox&logoColor=white)
![Proxmox](https://img.shields.io/badge/Proxmox-E57000?style=flat-square&logo=proxmox&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![Debian](https://img.shields.io/badge/Debian-A81D33?style=flat-square&logo=debian&logoColor=white)
![Cloudflare](https://img.shields.io/badge/Cloudflare-F38020?style=flat-square&logo=cloudflare&logoColor=white)
![Tailscale](https://img.shields.io/badge/Tailscale-242424?style=flat-square&logo=tailscale&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-000000?style=flat-square&logo=ollama&logoColor=white)
![Claude](https://img.shields.io/badge/Claude_Code-D97757?style=flat-square&logo=claude&logoColor=white)
![Blender](https://img.shields.io/badge/Blender-E87D0D?style=flat-square&logo=blender&logoColor=white)
![Zoho](https://img.shields.io/badge/Zoho-E42527?style=flat-square&logo=zoho&logoColor=white)

## <img src="assets/bar.svg" height="22" alt=""> How I work

- **Written down or it did not happen.** Every repo ends each working session with a worklog
  entry: done, tested, shipped, open.
- **Checks over memory.** Settings are verified in the output file, maps are checked by a
  script, a print is logged before it starts.
- **Public copies are generated.** Showcase repos are exported from the private ones by a script
  that refuses to write if an address, key or email survives, and gitleaks scans every push.
- **AI does a lot of the typing.** Commits written with Claude carry a co-author trailer, so
  it is visible which work was mine alone and which was not.

## <img src="assets/bar.svg" height="22" alt=""> Support

If CBLEsim helped you study, you can support it on [Ko-fi](https://ko-fi.com/cblesim).


<sub>Code in my public repos is MIT licensed; written docs are CC BY 4.0 unless a repo says
otherwise.</sub>
