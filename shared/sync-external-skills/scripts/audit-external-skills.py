#!/usr/bin/env python3
"""Audit skill-locker against upstream GitHub repos listed in CREDITS.md.

Stdlib-only, safe to rerun. Caches blobless clones in $TMPDIR/skill-locker-upstream.
"""
from __future__ import annotations

import argparse
import difflib
import json
import os
import re
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

GITHUB_URL = re.compile(
    r"https://github\.com/(?P<owner>[^/\s)]+)/(?P<repo>[^/\s)#]+)"
    r"(?:/tree/(?P<ref>[^/\s)]+)(?:/(?P<path>[^\s)]+))?)?"
)
TABLE_ROW = re.compile(r"^\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|$")
BACKTICK = re.compile(r"`([^`]+)`")


@dataclass
class CreditEntry:
    local_rel: str
    skill_label: str
    author: str
    repo_slug: str
    upstream_path: str
    changed: str


def git(repo: Path, *args: str, check: bool = True) -> str:
    proc = subprocess.run(
        ["git", "-C", str(repo), *args],
        text=True,
        capture_output=True,
    )
    if check and proc.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} failed in {repo}: {proc.stderr.strip()}")
    return proc.stdout.strip()


def find_skill_locker_root() -> Path:
    here = Path(__file__).resolve()
    for parent in here.parents:
        if (parent / "CREDITS.md").exists() and (parent / "bin/skill-locker").exists():
            return parent
    link = Path.home() / ".agents/skills/skill-locker"
    if link.exists():
        return link.resolve().parent.parent
    raise FileNotFoundError("Could not locate skill-locker repo root")


def parse_credits(credits_text: str, repo_root: Path) -> list[CreditEntry]:
    entries: list[CreditEntry] = []
    section = credits_text.split("## My own work")[0]
    for line in section.splitlines():
        m = TABLE_ROW.match(line.strip())
        if not m:
            continue
        col_skill, author, col_source, _lic, changed = [c.strip() for c in m.groups()]
        if col_skill in ("Skill", "---") or col_skill.startswith("---"):
            continue

        urls = list(GITHUB_URL.finditer(col_source))
        if not urls:
            continue

        # Strip parenthesized notes (e.g. "(trigger only; the workflow is in ...)")
        primary_col = re.sub(r"\([^)]*\)", "", col_skill)
        names = BACKTICK.findall(primary_col)
        if not names:
            continue

        # Multi-skill designer row (e.g. jakubkrehel/skills) or extras path
        for raw_name in names:
            if "/" in raw_name:
                local_rel = raw_name if (repo_root / raw_name).exists() else f"shared/{raw_name}"
            elif (repo_root / "shared" / raw_name).exists():
                local_rel = f"shared/{raw_name}"
            elif (repo_root / "extras/.agents/agent-skills/designer" / raw_name).exists():
                local_rel = f"extras/.agents/agent-skills/designer/{raw_name}"
            else:
                continue

            for um in urls:
                slug = f"{um.group('owner')}/{um.group('repo')}"
                up_path = (um.group("path") or "").rstrip("/")
                # When source links to repo root or skills/ parent, resolve by skill name
                if not up_path:
                    up_path = f"__SEARCH__:{Path(local_rel).name}"
                elif raw_name == "mathito-mode" and up_path == "pstack/skills":
                    entries.append(CreditEntry(local_rel, raw_name, author, slug, "pstack/skills/poteto-mode", changed))
                    swarm_local = "shared/mathito-mode/playbooks/swarm.md"
                    if (repo_root / swarm_local).exists():
                        entries.append(CreditEntry(swarm_local, "mathito-mode/playbooks/swarm.md", author, slug, "pstack/skills/swarm/SKILL.md", "yes"))
                    for pf in sorted((repo_root / "shared/mathito-mode/principles").glob("*.md")):
                        entries.append(
                            CreditEntry(
                                f"shared/mathito-mode/principles/{pf.name}",
                                f"principle-{pf.stem}",
                                author,
                                slug,
                                f"pstack/skills/principle-{pf.stem}/SKILL.md",
                                "no",
                            )
                        )
                    continue
                entries.append(CreditEntry(local_rel, raw_name, author, slug, up_path, changed))
    return entries


def sync_upstream_repo(slug: str, cache_dir: Path, fetch: bool) -> Path:
    dest = cache_dir / slug.replace("/", "__")
    url = f"https://github.com/{slug}.git"
    if not dest.exists():
        cache_dir.mkdir(parents=True, exist_ok=True)
        subprocess.run(
            ["git", "clone", "--filter=blob:none", "--quiet", url, str(dest)],
            check=True,
        )
    elif fetch:
        git(dest, "fetch", "--prune", "--quiet", "origin")
        head_ref = git(dest, "symbolic-ref", "--quiet", "refs/remotes/origin/HEAD", check=False)
        target = head_ref or "origin/main"
        git(dest, "reset", "--hard", "--quiet", target)
    return dest


def resolve_upstream_path(repo_dir: Path, raw_path: str) -> str:
    if not raw_path.startswith("__SEARCH__:"):
        return raw_path
    name = raw_path.split(":", 1)[1]
    for md in repo_dir.rglob("SKILL.md"):
        if md.parent.name == name:
            return str(md.parent.relative_to(repo_dir))
    return name


def read_tree(path: Path, strip_frontmatter: bool = False) -> dict[str, str]:
    if path.is_file():
        txt = path.read_text(errors="replace")
        if strip_frontmatter:
            txt = re.sub(r"^---\n.*?\n---\n+", "", txt, flags=re.S)
        return {"": txt.strip() + "\n"}
    out: dict[str, str] = {}
    for f in sorted(path.rglob("*")):
        if f.is_file() and not f.name.startswith("LICENSE"):
            out[str(f.relative_to(path))] = f.read_text(errors="replace")
    return out


def frontmatter_description(skill_md: Path) -> str:
    txt = skill_md.read_text(errors="replace")
    m = re.match(r"---\n(.*?)\n---\n", txt, re.S)
    if not m:
        return ""
    body = m.group(1)
    dm = re.search(r"description:\s*(.*(?:\n[ \t]+.*)*)", body)
    if not dm:
        return ""
    val = " ".join(dm.group(1).split())
    return val.lstrip(">- ").strip("\"'")


def find_changelog_mentions(repo_dir: Path, skill_name: str) -> list[str]:
    cl = repo_dir / "CHANGELOG.md"
    if not cl.exists():
        return []
    hits = []
    for line in cl.read_text(errors="replace").splitlines():
        if skill_name in line and any(w in line.lower() for w in ("remove", "drop", "deprecat", "delete", "rename")):
            hits.append(line.strip())
    return hits[:3]


def audit(
    sl_root: Path,
    cache_dir: Path,
    filters: list[str],
    fetch: bool,
    since_override: str | None,
) -> dict:
    credits_text = (sl_root / "CREDITS.md").read_text()
    entries = parse_credits(credits_text, sl_root)

    if filters:
        low = [f.lower() for f in filters]
        entries = [
            e
            for e in entries
            if any(
                f in e.author.lower() or f in e.repo_slug.lower() or f in e.skill_label.lower()
                for f in low
            )
        ]

    slugs = sorted({e.repo_slug for e in entries})
    repo_dirs = {slug: sync_upstream_repo(slug, cache_dir, fetch) for slug in slugs}

    ext_file = sl_root / "external-skills.txt"
    external_names = (
        {l.split("#")[0].strip() for l in ext_file.read_text().splitlines()} - {""}
        if ext_file.exists()
        else set()
    )

    installed_names = {d.name for d in (sl_root / "shared").iterdir() if d.is_dir()}
    installed_names |= {
        f"principle-{p.stem}" for p in (sl_root / "shared/mathito-mode/principles").glob("*.md")
    }
    referenced_upstream_names: set[tuple[str, str]] = set()

    updates = []
    removals = []
    up_to_date = []

    for e in entries:
        rdir = repo_dirs[e.repo_slug]
        up_rel = resolve_upstream_path(rdir, e.upstream_path)
        up_path = rdir / up_rel
        local_path = sl_root / e.local_rel

        if up_path.is_dir():
            referenced_upstream_names.add((e.repo_slug, up_path.name))
        elif up_path.name == "SKILL.md":
            referenced_upstream_names.add((e.repo_slug, up_path.parent.name))

        if not up_path.exists():
            del_commit = git(
                rdir,
                "log",
                "-n",
                "1",
                "--format=%h %ad %s%n%b",
                "--date=short",
                "--",
                up_rel,
                check=False,
            )
            removals.append(
                {
                    "local": e.local_rel,
                    "author": e.author,
                    "repo": e.repo_slug,
                    "upstream_path": up_rel,
                    "deletion_commit": del_commit.strip(),
                    "changelog": find_changelog_mentions(rdir, Path(e.local_rel).name),
                }
            )
            continue

        is_principle = e.local_rel.startswith("shared/mathito-mode/principles/")
        lf = read_tree(local_path)
        uf = read_tree(up_path, strip_frontmatter=is_principle)
        same = lf == uf

        local_added = git(
            sl_root,
            "log",
            "--diff-filter=A",
            "--follow",
            "--format=%ad",
            "--date=short",
            "--",
            e.local_rel,
            check=False,
        )
        since = since_override or (local_added.splitlines()[-1] if local_added else "2026-01-01")
        up_commits_raw = git(
            rdir,
            "log",
            f"--since={since}",
            "--format=%h %ad %s",
            "--date=short",
            "--",
            up_rel,
            check=False,
        )
        up_commits = [l for l in up_commits_raw.splitlines() if l.strip()]
        up_last = git(rdir, "log", "-1", "--format=%h %ad %s", "--date=short", "--", up_rel, check=False)

        if same:
            up_to_date.append({"local": e.local_rel, "repo": e.repo_slug, "up_last": up_last})
            continue

        # Count diff lines across shared files
        diff_lines = 0
        only_local = sorted(set(lf) - set(uf))
        only_up = sorted(set(uf) - set(lf))
        for k in sorted(set(lf) & set(uf)):
            if lf[k] != uf[k]:
                diff_lines += sum(
                    1
                    for _ in difflib.unified_diff(
                        lf[k].splitlines(), uf[k].splitlines(), lineterm="", n=0
                    )
                )

        updates.append(
            {
                "local": e.local_rel,
                "author": e.author,
                "repo": e.repo_slug,
                "upstream_path": up_rel,
                "changed_in_credits": e.changed,
                "since": since,
                "up_last": up_last,
                "up_commits": up_commits,
                "diff_lines": diff_lines,
                "only_local_files": only_local,
                "only_upstream_files": only_up,
            }
        )

    # Scope uninstalled-skill scan to each repo's tracked skill roots (e.g. pstack/skills, skills)
    repo_scan_roots: dict[str, set[str]] = {slug: set() for slug in slugs}
    for e in entries:
        rdir = repo_dirs[e.repo_slug]
        up_rel = resolve_upstream_path(rdir, e.upstream_path)
        parts = Path(up_rel).parts
        if "skills" in parts:
            idx = parts.index("skills")
            repo_scan_roots[e.repo_slug].add(str(Path(*parts[: idx + 1])))
        elif (rdir / "skills").is_dir():
            repo_scan_roots[e.repo_slug].add("skills")

    new_skills = []
    for slug in slugs:
        rdir = repo_dirs[slug]
        roots = sorted(repo_scan_roots[slug]) or ["."]
        seen_mds: set[Path] = set()
        for root_rel in roots:
            scan_dir = rdir / root_rel
            if not scan_dir.exists():
                continue
            for md in sorted(scan_dir.rglob("SKILL.md")):
                if md in seen_mds or any(part in ("node_modules", "test", "tests", ".git") for part in md.parts):
                    continue
                seen_mds.add(md)
                name = md.parent.name
                if name in installed_names or (slug, name) in referenced_upstream_names:
                    continue
                rel = str(md.parent.relative_to(rdir))
                added_raw = git(
                    rdir,
                    "log",
                    "--diff-filter=A",
                    "--format=%ad %h %s",
                    "--date=short",
                    "--",
                    str(md.relative_to(rdir)),
                    check=False,
                )
                added = added_raw.splitlines()[-1] if added_raw else ""
                last = git(rdir, "log", "-1", "--format=%ad %h", "--date=short", "--", rel, check=False)
                new_skills.append(
                    {
                        "repo": slug,
                        "name": name,
                        "path": rel,
                        "added": added,
                        "last": last,
                        "in_external_skills_txt": name in external_names,
                        "description": frontmatter_description(md),
                    }
                )

    return {
        "cache_dir": str(cache_dir),
        "repos": slugs,
        "updates": updates,
        "removals": removals,
        "new_skills": new_skills,
        "up_to_date_count": len(up_to_date),
    }


def print_markdown(report: dict) -> None:
    print(f"# External skills audit ({len(report['repos'])} repos)\n")
    print(f"Cache: `{report['cache_dir']}`")
    print(
        f"Summary: {len(report['updates'])} differing, "
        f"{len(report['removals'])} removed upstream, "
        f"{len(report['new_skills'])} uninstalled upstream, "
        f"{report['up_to_date_count']} identical.\n"
    )

    print("## Differing skills\n")
    for i, u in enumerate(report["updates"], 1):
        tag = "adapted" if u["changed_in_credits"].startswith("yes") else "exact"
        print(f"- **U{i}** `{u['local']}` ({tag}, `{u['repo']}:{u['upstream_path']}`)")
        print(f"  - Upstream last: {u['up_last']} | Diff lines: {u['diff_lines']}")
        if u["only_local_files"]:
            print(f"  - Local-only files ({len(u['only_local_files'])}): {', '.join(u['only_local_files'][:5])}")
        if u["only_upstream_files"]:
            print(f"  - Upstream-only files ({len(u['only_upstream_files'])}): {', '.join(u['only_upstream_files'][:5])}")
        if u["up_commits"]:
            print(f"  - Upstream commits since {u['since']} ({len(u['up_commits'])}):")
            for c in u["up_commits"][:8]:
                print(f"    - {c}")

    print("\n## Removed upstream\n")
    if not report["removals"]:
        print("(none)\n")
    for i, r in enumerate(report["removals"], 1):
        print(f"- **R{i}** `{r['local']}` (`{r['repo']}:{r['upstream_path']}`)")
        first_line = r["deletion_commit"].splitlines()[0] if r["deletion_commit"] else "unknown"
        print(f"  - Deletion commit: {first_line}")
        for cl in r["changelog"]:
            print(f"  - Changelog: {cl}")

    print("\n## Uninstalled upstream skills\n")
    for i, n in enumerate(report["new_skills"], 1):
        ext = " [in external-skills.txt]" if n["in_external_skills_txt"] else ""
        print(f"- **N{i}** `{n['name']}` (`{n['repo']}:{n['path']}`){ext}")
        print(f"  - Added: {n['added']} | Last: {n['last']}")
        print(f"  - Description: {n['description']}")


def self_test() -> None:
    sample = """# Credits
| Skill | Author | Source | License | Changed |
|---|---|---|---|---|
| `ponytail` | Dietrich Gebert | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail/tree/main/skills/ponytail) | MIT | no |
| `resolving-merge-conflicts` | Matt Pocock | [mattpocock/skills](https://github.com/mattpocock/skills/tree/153fc1b/skills/engineering/resolving-merge-conflicts) | MIT | no |
## My own work
- `shared/sync-external-skills/`
"""
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        (root / "shared/ponytail").mkdir(parents=True)
        (root / "shared/resolving-merge-conflicts").mkdir(parents=True)
        parsed = parse_credits(sample, root)
        assert len(parsed) == 2, f"expected 2 entries, got {len(parsed)}"
        assert parsed[0].repo_slug == "DietrichGebert/ponytail"
        assert parsed[0].upstream_path == "skills/ponytail"
        assert parsed[1].upstream_path == "skills/engineering/resolving-merge-conflicts"
    print("self-test passed")


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--filter", "-f", action="append", default=[], help="Filter by author, repo slug, or skill name (repeatable)")
    p.add_argument("--cache", type=Path, default=Path(tempfile.gettempdir()) / "skill-locker-upstream", help="Cache directory for upstream clones")
    p.add_argument("--no-fetch", action="store_true", help="Reuse cached clones without fetching")
    p.add_argument("--since", help="Override commit lookback date (YYYY-MM-DD)")
    p.add_argument("--json", action="store_true", help="Output JSON instead of Markdown")
    p.add_argument("--self-test", action="store_true", help="Run built-in parser self-test and exit")
    args = p.parse_args()

    if args.self_test:
        self_test()
        return 0

    sl_root = find_skill_locker_root()
    report = audit(sl_root, args.cache, args.filter, fetch=not args.no_fetch, since_override=args.since)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print_markdown(report)
    return 0


if __name__ == "__main__":
    sys.exit(main())
