#!/usr/bin/env python3
"""Safely inspect or extract an offmold Brief Builder folder or .zip archive."""

import argparse
import json
import pathlib
import sys
import zipfile


def safe_extract_zip(zip_path: pathlib.Path, out_dir: pathlib.Path) -> pathlib.Path:
    out_resolved = out_dir.resolve()
    with zipfile.ZipFile(zip_path, "r") as zf:
        for member in zf.infolist():
            member_path = (out_resolved / member.filename).resolve()
            if not str(member_path).startswith(str(out_resolved)):
                raise ValueError(f"Blocked unsafe zip path: {member.filename}")
        zf.extractall(out_resolved)
    # If zip contains a single top-level folder (standard offmold export), return it
    entries = [p for p in out_resolved.iterdir()]
    if len(entries) == 1 and entries[0].is_dir():
        return entries[0]
    return out_resolved


def list_assets(folder: pathlib.Path) -> list[str]:
    if not folder.exists() or not folder.is_dir():
        return []
    return sorted(
        f"{p.name} ({p.stat().st_size:,} B)"
        for p in folder.iterdir()
        if p.is_file()
    )


def summarize(brief_dir: pathlib.Path) -> None:
    print(f"BRIEF_DIR: {brief_dir}")

    for name in ("PROMPT.md", "BRIEF.md", "REFERENCES.txt", "brief.json"):
        p = brief_dir / name
        print(f"  {name}: {'OK' if p.is_file() else 'MISSING'}")

    logos = list_assets(brief_dir / "assets" / "logos")
    refs = list_assets(brief_dir / "assets" / "references")
    print(f"\nASSETS/LOGOS ({len(logos)}):")
    for item in logos:
        print(f"  - {item}")
    print(f"\nASSETS/REFERENCES ({len(refs)}):")
    for item in refs:
        print(f"  - {item}")

    json_path = brief_dir / "brief.json"
    if json_path.is_file():
        data = json.loads(json_path.read_text(encoding="utf-8"))
        print("\nSNITCH_INTAKE_LOCK (FROM BRIEF.JSON):")
        print(f"  mode: {data.get('mode', 'build')}")
        print(f"  brandName: {data.get('brandName') or '(TBD)'}")
        types = list(data.get("projectTypes") or [])
        custom = (data.get("customProjectType") or "").strip()
        if custom:
            types.append(custom)
        print(f"  projectTypes: {', '.join(types) or '(unspecified)'}")
        print(f"  professionalism: {data.get('professionalism', '(open)')}")
        print(f"  vibeTags: {', '.join(data.get('vibeTags') or []) or '(open)'}")
        print(
            f"  dials: variance={data.get('variance', 8)}, "
            f"motion={data.get('motion', 6)}, density={data.get('density', 4)}"
        )
        print(f"  primaryGoal: {data.get('primaryGoal') or '(open)'}")
        print(f"  audience: {data.get('audience') or '(infer)'}")
        print(f"  techStack: {data.get('techStack') or '(open)'}")
        print(f"  targetAgent: {data.get('targetAgent') or '(any)'}")
        igs = data.get("instagramHandles") or []
        urls = data.get("referenceUrls") or []
        if igs:
            print(f"  instagramHandles: {', '.join(igs)}")
        if urls:
            print(f"  referenceUrls: {', '.join(urls)}")
        avoids = data.get("avoidDefaults") or []
        if avoids:
            print(f"  avoidDefaults: {'; '.join(avoids)}")
        notes = (data.get("extraNotes") or "").strip()
        if notes:
            print(f"  extraNotes: {notes}")


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    ap = argparse.ArgumentParser(
        description="Safely extract and summarize an offmold Brief Builder .zip or folder."
    )
    ap.add_argument("target", help="Path to *-offmold-brief.zip or extracted brief folder")
    ap.add_argument(
        "--out",
        default="",
        help="Optional output directory when extracting a .zip (defaults to sibling folder)",
    )
    args = ap.parse_args()

    target = pathlib.Path(args.target).expanduser().resolve()
    if not target.exists():
        sys.exit(f"error: target not found: {target}")

    if target.is_file() and target.suffix.lower() == ".zip":
        out_dir = (
            pathlib.Path(args.out).expanduser().resolve()
            if args.out
            else target.parent / target.stem
        )
        out_dir.mkdir(parents=True, exist_ok=True)
        brief_dir = safe_extract_zip(target, out_dir)
        print(f"EXTRACTED: {target} -> {brief_dir}\n")
    elif target.is_dir():
        brief_dir = target
    else:
        sys.exit(f"error: expected a .zip file or directory, got: {target}")

    summarize(brief_dir)


if __name__ == "__main__":
    main()
