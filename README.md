# offmold

offmold is an agent skill for making distinctive, carefully engineered websites and brand systems. It combines anti-default creative direction, bespoke web engineering, and production-level craft checks.

See the live showcase: https://off-mold.vercel.app  
Build a project brief zip: https://off-mold.vercel.app/#brief

## What it does

- **Originality:** rolls creative seeds across visual, text, and idea axes, then records visual moves to help keep projects distinct.
- **Bespoke engineering:** uses design-system references and explicit decisions for theme, colour, typography, shape, and interaction.
- **Production craft:** checks whether visual methods match the medium, builds interactive Brand Monuments, and runs read-only Snitch audits across identity, philosophy, visual language, interaction philosophy, and technical execution.

## Repository layout

```text
offmold/
├── SKILL.md
├── references/
│   ├── brand-monuments.md
│   ├── code-and-systems.md
│   └── visuals-method.md
└── scripts/
    ├── check.py
    ├── history.py
    ├── ingest_brief.py
    ├── moves.py
    ├── rough.py
    └── seed.py
```

- `SKILL.md`: core workflow, Snitch persona, and the Stage 0 to 5 pipeline.
- `references/brand-monuments.md`: four-axis monument grammar and 19 archetypes.
- `references/code-and-systems.md`: path geometry, seeded PRNG, animation skeletons, and design-system installs.
- `references/visuals-method.md`: method guidance for print, screens, cameras, and physical surfaces.
- `scripts/seed.py`: rolls creative seeds across visual, text, and idea axes.
- `scripts/moves.py`: adds, lists, and deduplicates logged visual moves.
- `scripts/history.py`: shared JSONL history helper used by the seed and move tools.
- `scripts/rough.py`: introduces controlled irregularity into clean SVG geometry.
- `scripts/check.py`: renders SVGs at full size and 64px, then checks common visual and text issues.
- `scripts/ingest_brief.py`: safely extracts and summarizes a `*-offmold-brief.zip` package or folder exported from the Brief Builder.

## Install

Each command clones the skill directly into the standard skill directory for that agent.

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

**Codex and other agents using the shared skills directory**
```bash
mkdir -p ~/.agents/skills
git clone https://github.com/rudrav21/OffMold.git ~/.agents/skills/offmold
```

Restart or refresh your agent after installation if it does not discover the skill automatically.

## Use

Invoke `/offmold` and choose a mode:

- **Build:** create a new site or brand system through the full workflow.
- **Upgrade:** improve an existing project while preserving its intended identity.
- **Snitch:** run a read-only critique across the five audit layers.

The helper scripts can also be run directly from the repository root:

```bash
# Roll a visual seed (also supports: text, idea)
python scripts/seed.py visual

# Add a move, then review recent moves
python scripts/moves.py add "poster: layered cut-paper forms"
python scripts/moves.py show --last 12

# Render and inspect an SVG, including the 64px check
python scripts/check.py path/to/design.svg

# Extract and summarize a Brief Builder zip package or folder
python scripts/ingest_brief.py path/to/project-offmold-brief.zip
```

The SVG checker requires Python packages `numpy` and `Pillow`, plus either `rsvg-convert` or `cairosvg` with a working Cairo library.

## License

MIT. See [LICENSE](LICENSE).

Made by ILikeParatha.

## Credits & Licenses

- Built by **ILikeParatha** (combining `antisloppy` with two MIT-licensed open-source skills):
  - [antialgorithm](https://github.com/mankidev/antialgorithm) by **mankidev** (MIT License)
  - `design-taste-frontend` (`taste-skill`) by **Leon Lin (@Leonxlnx)** (MIT License)
- See [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) for full third-party license notices.
