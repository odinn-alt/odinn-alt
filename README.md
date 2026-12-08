<img src="assets/banner.svg" alt="Odinn W. McLoughlin: sales, marketing, and the systems behind them" width="100%">

I run sales and marketing for a bonded-warehouse and cross-border 3PL in Buffalo, and I build
the software that runs it. On my own time I built [CBLEsim](https://cblesim.com), an exam
platform for the U.S. Customs Broker License, and I run a homelab with a private AI stack.
Most of what I build, I build with AI agents, and I keep the method written down.

[Portfolio](https://odinn-alt.github.io) · [LinkedIn](https://www.linkedin.com/in/odinn-mcloughlin-423668271/) · [CBLEsim](https://cblesim.com)

## At a glance

| Area | What |
|---|---|
| **Day job** | Sales and marketing coordinator at NEXgistics. I also build its CRM and pricing tools, outbound and nurture automation, content system and the server they run on, and I maintain its warehouse integrations |
| **Own product** | CBLEsim: every released CBP exam, the 19 CFR and HTSUS it is graded against, a timed mock that behaves like the real exam. Founder and sole engineer since June 2026 |
| **At home** | A Proxmox server with 13 services on ZFS, and local models on a gaming PC with an agent that opens pull requests |
| **Hobby** | Resin miniatures, with a print log analysed like an experiment |
| **Education** | M.A. Communication, University at Buffalo |

## Public projects

Each one has a README, a build-from-zero walkthrough with a check after every step, a six-page
wiki (history, architecture, decisions and lessons, runbook, metrics) and a monthly worklog.

| Project | What it is | Highlights |
|---|---|---|
| [**homelab**](https://github.com/odinn-alt/homelab) | One quiet tower running the house: storage, media, photos, DNS, VPN, monitoring, AI | Proxmox 9, ZFS RAIDZ1 on 3 × 18 TB, 13 services in LXC, a VPN download pipeline that repairs itself, WireGuard as the only way in |
| [**local-ai-stack**](https://github.com/odinn-alt/local-ai-stack) | Self-hosted AI: local models, a chat app for the house, and an agent that writes code | Ollama on an RTX 5070 Ti, Open WebUI with private search, a Hermes agent whose code goes through a builder, breaker and reviewer committee before a pull request |
| [**workspace-system**](https://github.com/odinn-alt/workspace-system) | How I organize every project so an agent can start from the files alone | A partitioned memory hub, `AGENTS.md` maps, folder contracts, and Python checks that catch maps drifting |
| [**resin-print-pipeline**](https://github.com/odinn-alt/resin-print-pipeline) | Resin miniature printing where nothing is assumed | Settings read back from the sliced file's bytes, an island check on the layer images, an append-only log shared by two AI agents |

## Private projects

Source is private; the descriptions are here so the work is visible.

| Project | What it is | Stack |
|---|---|---|
| **CBLEsim** ([live site](https://cblesim.com)) | Study platform for the U.S. Customs Broker License Exam: question bank with official citations, full-text 19 CFR and HTSUS readers, timed mock exam, spaced repetition, community forum | Python, React and TypeScript, SQLite, self-hosted |
| **EVE Trader** | A pre-registered strategy lab: strategies are written down before they are tested, compete in a daily arena, and the survivors paper-trade through Alpaca. Run day to day by a Claude operator under a written charter | Python, scheduled tasks, Alpaca paper API |
| **Warline** | A 50 versus 50 modern squad war game for Roblox, with a Skirmish mode, progression and a Blender art pipeline | Luau, Rojo, Blender |
| **Wave Rush** | A surfing endless runner for Roblox | Luau, Rojo |
| **Prospector** | Job discovery desktop app: scans job boards, vets listings with AI, drafts tailored cover letters | Python, AI |

## Tools I use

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

## How I work

- **Written down or it did not happen.** Every repo ends each working session with a worklog
  entry: done, tested, shipped, open.
- **Checks over memory.** Settings are verified in the output file, maps are checked by a
  script, a print is logged before it starts.
- **Public copies are generated.** Showcase repos are exported from the private ones by a script
  that refuses to write if an address, key or email survives.
- **AI does a lot of the typing.** Commits written with Claude carry a co-author trailer, so
  it is visible which work was mine alone and which was not.
