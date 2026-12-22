<p align="center">
  <a href="https://off-mold.vercel.app">
    <img src="assets/hero-banner.png" alt="offmold: Break the average before you ship" width="100%" />
  </a>
</p>

<p align="center">
  <a href="https://off-mold.vercel.app"><img src="https://img.shields.io/badge/Live_Showcase-off--mold.vercel.app-FF3B1F?style=for-the-badge&labelColor=111318" alt="Live Showcase" /></a>
  <a href="https://off-mold.vercel.app/#brief"><img src="https://img.shields.io/badge/Brief_Builder-Export_.zip-D6FF00?style=for-the-badge&labelColor=111318" alt="Brief Builder" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-0099FF?style=for-the-badge&labelColor=111318" alt="MIT License" /></a>
  <img src="https://hits.sh/github.com/rudrav21/OffMold.svg?style=for-the-badge&label=VIEWS&color=FF3B1F&labelColor=111318" alt="Repository Views" />
</p>

**offmold** is an open-source agent skill for **Antigravity**, **Claude Code**, and **Codex**. It stops AI coding agents from shipping the same recycled layouts, colors, and copy by fusing three disciplines into one local skill folder:

1. **Anti-default originality:** forces the agent to name and reject the obvious AI pick, roll creative seeds outside its defaults, and log every project's main visual move so consecutive builds stay distinct.
2. **Bespoke web engineering:** sets three explicit dials (`DESIGN_VARIANCE`, `MOTION_INTENSITY`, `VISUAL_DENSITY`), locks one theme/accent/type/shape system, and uses real official design systems when they fit.
3. **Production craft & Snitch QA:** builds interactive 60 FPS Brand Monuments, demands true `stroke-dashoffset` curved-path geometry (never diagonal `clip-path` cuts), and runs ruthless read-only **Snitch** audits before shipping.

---

## Workflow

<p align="center">
  <img src="assets/workflow-diagram.png" alt="offmold Stage 0 to Stage 5 workflow diagram" width="100%" />
</p>

---

## Before vs. After (Visual Proof)

Same brief (*"Build a promo site for an AI agent skill"*). Plain prompt default on the left vs. `/offmold` on the right:

<p align="center">
  <a href="https://off-mold.vercel.app">
    <img src="assets/before-after.png" alt="Side-by-side comparison: plain prompt default vs. offmold output" width="100%" />
  </a>
</p>

---

## Build a Project Brief (`.zip` Export)

Stop typing messy one-line prompts. Open the **[Brief Builder & Goal Decider](https://off-mold.vercel.app/#brief)** to configure everything visually in 5 steps:

- **Goal & Mode:** pick `Build`, `Upgrade (preserve | overhaul)`, or `Snitch (audit | install)` + project format
- **Tone & Dials:** choose professionalism register (`Executive / Corporate` to `Raw / Zine / Brutalist`), vibe tags, audience, main CTA, and the 3 `offmold` dials
- **Identity & Guardrails:** set brand name, tagline, URL, color direction, tech stack, and AI defaults to block
- **Assets & References:** upload real **logos** (`assets/logos/`), **reference photos/screenshots** (`assets/references/`), **Instagram pages**, and **web inspiration links**
- **Download `.zip`:** packs `PROMPT.md`, `BRIEF.md`, `REFERENCES.txt`, `brief.json`, and your real assets locally in your browser (zero backend)

Drop that `.zip` or unzipped folder straight into your agent and invoke `/offmold`. The skill automatically extracts and summarizes it using `scripts/ingest_brief.py`.

---

## Meet Snitch (Read-Only Fault-Finder)

**Snitch** is the design authority persona built into `offmold`. Before changing a line of code, it inspects the project across five layers:

| Layer | What it checks |
| --- | --- |
| **Identity** | Real assets, brand voice, offerings, and constraints (zero invented metrics) |
| **Philosophy** | Core principles separating user intent from creative proposals |
| **Visual language** | Theme lock, max 1 primary accent, typography descenders, shape system |
| **Interaction philosophy** | 60 FPS motion budget, `prefers-reduced-motion`, true curved-path geometry |
| **Technical execution** | WCAG AA contrast, zero overflow, zero console errors, clean production build |

Every finding is tagged **`[OBJECTIVE]`** or **`[SUBJECTIVE]`** and grouped by **`BLOCKER`**, **`MAJOR`**, or **`NIT`**.

---

## Install

Clone directly into your coding agent's skills directory:

**Antigravity**
```bash
mkdir -p ~/.gemini/config/skills
git clone https://github.com/rudrav21/OffMold.git ~/.gemini/config/skills/offmold
```

**Claude Code**
```bash
mkdir -p ~/.claude/skills
git clone https://github.com/rudrav21/OffMold.git ~/.claude/skills/offmold
```

**Codex & Shared Agents Directory**
```bash
mkdir -p ~/.agents/skills
git clone https://github.com/rudrav21/OffMold.git ~/.agents/skills/offmold
```

Restart or refresh your agent if it does not detect `/offmold` automatically.

---

## Repository Layout & Python Helpers

```text
OffMold/
├── SKILL.md                     # Core workflow, Snitch persona & Stage 0-5 pipeline
├── THIRD_PARTY_NOTICES.md       # MIT notices for antialgorithm & taste-skill
├── assets/                      # README banner & workflow diagram
├── references/
│   ├── brand-monuments.md       # 4-axis monument grammar + 19 archetypes
│   ├── code-and-systems.md      # stroke-dashoffset, mulberry32, scroll & DS installs
│   └── visuals-method.md        # Method honesty for print, screens, camera & craft
└── scripts/
    ├── ingest_brief.py          # Extract & summarize Brief Builder .zip packages
    ├── seed.py                  # Roll non-repeating creative seeds
    ├── moves.py                 # Log & deduplicate visual moves (JSONL)
    ├── history.py               # Shared history store helper
    ├── rough.py                 # Controlled irregularity for hand-made SVGs
    └── check.py                 # Render & lint SVGs at full size and 64px
```

Run any helper directly with Python:

```bash
# 1. Extract and summarize a Brief Builder zip package
python scripts/ingest_brief.py path/to/project-offmold-brief.zip

# 2. Roll a visual, text, or idea seed
python scripts/seed.py visual

# 3. Log and inspect recent visual moves
python scripts/moves.py add "poster: 3-ink risograph misregistration plates"
python scripts/moves.py show --last 12

# 4. Render and audit an SVG at full size and 64px
python scripts/check.py path/to/mark.svg
```

*(Note: `scripts/check.py` requires `numpy` and `Pillow`, plus `rsvg-convert` or `cairosvg`.)*

---

## Viewers & Repository Growth

<p align="center">
  <img src="https://hits.sh/github.com/rudrav21/OffMold.svg?view=today-total&style=for-the-badge&label=TODAY%20%2F%20TOTAL%20VIEWS&color=D6FF00&labelColor=111318" alt="Today and Total Repository Views" />
  <img src="https://img.shields.io/github/stars/rudrav21/OffMold?style=for-the-badge&color=0099FF&labelColor=111318" alt="GitHub Stars" />
  <img src="https://img.shields.io/github/forks/rudrav21/OffMold?style=for-the-badge&color=FF3B1F&labelColor=111318" alt="GitHub Forks" />
</p>

<p align="center">
  <a href="https://star-history.com/#rudrav21/OffMold&Date">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=rudrav21/OffMold&type=Date&theme=dark" />
      <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=rudrav21/OffMold&type=Date" />
      <img alt="OffMold Star History Chart" src="https://api.star-history.com/svg?repos=rudrav21/OffMold&type=Date" width="100%" />
    </picture>
  </a>
</p>

*(Live GitHub traffic graphs for unique visitors & clones are always tracked privately under **Insights → Traffic** on this repository.)*

---

## Credits & Licenses

Released under the **MIT License**. See [`LICENSE`](LICENSE) and [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).

- Built by **ILikeParatha** (combining `antisloppy` with two MIT-licensed open-source skills):
  - [antialgorithm](https://github.com/mankidev/antialgorithm) by **mankidev** (MIT License)
  - `design-taste-frontend` (`taste-skill`) by **Leon Lin (@Leonxlnx)** (MIT License)
