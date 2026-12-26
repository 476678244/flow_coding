"""Portable feature scaffolding. Run from the product repo, not the skill repo."""
import argparse
import json
import re
from pathlib import Path


TEMPLATES = Path(__file__).resolve().parents[1] / "templates"
STAGES = ("classify", "define", "plan", "build", "verify", "review", "QA_Check", "deliver")


def resume(feature):
    """Read only the stage files; the summary table can be stale."""
    folder = Path("features") / feature
    track = folder / "track"
    next_stage = None
    docs = False
    for seq, stage in enumerate(STAGES, 1):
        filename = f"{seq:02}-{stage.lower().replace('_', '-')}.md"
        path = track / filename
        if list(track.glob(f"{seq:02}-*.md")) != [path]:
            raise ValueError(f"missing or ambiguous stage: {path}")
        text = path.read_text(encoding="utf-8")
        header, sep, body = text.partition("\n---\n")
        if not sep or not header.startswith("---\n"):
            raise ValueError(f"invalid frontmatter: {path}")
        fields = re.findall(r"^(stage|seq|status):[ \t]*(.*)$", header, re.M)
        meta = dict(fields)
        if len(fields) != 3 or meta.get("stage") != stage or meta.get("seq") != str(seq):
            raise ValueError(f"invalid stage identity: {path}")
        status = meta.get("status")
        if stage == "classify":
            docs = bool(re.search(r"^\| *type *\| *`?docs`? *\|", body, re.M))
        if status == "skipped" and not (docs and stage in ("plan", "build")):
            raise ValueError(f"illegal skip: {path}")
        if next_stage and status != "not_started":
            raise ValueError(f"{path} advanced before {next_stage['stage']}")
        if status in ("not_started", "in_progress", "blocked"):
            if not next_stage:
                next_stage = {"stage": stage, "status": status, "path": str(path)}
        elif status not in ("done", "skipped"):
            raise ValueError(f"invalid status: {path}")
        if stage == "define" and status == "done":
            for name in ("Index.md", "spec.md", "acceptance.md", "references/Index.md"):
                artifact = folder / name
                content = artifact.read_text(encoding="utf-8")
                if not content.strip() or "看得见的 X → 跨过 <边界> → 仍能做 Y" in content:
                    raise ValueError(f"unfinished contract: {artifact}")
        if stage == "verify" and status == "done":
            for test in folder.glob("test_*"):
                if test.is_file() and test.name.endswith((".py", ".spec.ts")):
                    code = test.read_text(encoding="utf-8")
                    if "define only: replace before verify" in code or "expect.soft(true," in code:
                        raise ValueError(f"test placeholder: {test}")
    print(json.dumps({"feature": feature, "next": next_stage, "scope": "track-only"}))


def scaffold(feature, dom, track_only):
    folder = Path("features") / feature
    slug = feature.replace("-", "_")

    def render(text):
        return text.replace("__feature_id__", feature).replace("__id__", slug).replace("__slug__", slug)

    track_files = ["Index.md", "tests.md"] + [
        f"{seq:02}-{stage.lower().replace('_', '-')}.md" for seq, stage in enumerate(STAGES, 1)
    ]
    files = {"track/" + name: (TEMPLATES / "track" / name).read_text(encoding="utf-8")
             for name in track_files}
    if track_only:
        if not folder.is_dir():
            raise ValueError(f"Missing feature: {folder}")
        (folder / "track").mkdir()
    else:
        contract = "看得见的 X → 跨过 <边界> → 仍能做 Y"
        files.update({
            "Index.md": f"# {feature}\n\n路线图已占，未实现\n\n{contract}\n\n"
                        "[规格](spec.md) · [验收](acceptance.md) · [计划](plan.md) · "
                        "[取舍](notes.md) · [依据](references/Index.md) · [进度](track/Index.md)\n",
            "spec.md": f"# 规格\n\n{contract}\n\n## 目标\n\n## 行为\n\n## 先验\n\n## 不做\n\n## API 响应\n",
            "acceptance.md": f"# 验收\n\n- [ ] keep · regression · {contract}\n",
            "plan.md": "# 里程碑\n\n## once\n\n## keep\n",
            "notes.md": "# 取舍\n",
            "references/Index.md": "# 第三方依据\n\n| 来源 | 用途 |\n| --- | --- |\n",
        })
        for kind in ("unit", "regression"):
            files[f"test___id___{kind}.py"] = (
                'import pytest\n\n\n@pytest.mark.skip(reason="define only: replace before verify")\n'
                f'def test_{kind}_placeholder():\n    raise NotImplementedError\n')
        if dom:
            for name in ("demo.html", "test___id___e2e.spec.ts"):
                files[name] = (TEMPLATES / name).read_text(encoding="utf-8")
        folder.mkdir(parents=True)
    for name, text in files.items():
        path = folder / render(name)
        path.parent.mkdir(exist_ok=True)
        with path.open("x", encoding="utf-8") as out:
            out.write(render(text))
    print(f"{folder}: draft only; fill contracts and register in features/Index.md")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("feature")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--dom", action="store_true")
    mode.add_argument("--no-dom", action="store_true")
    mode.add_argument("--track-only", action="store_true")
    mode.add_argument("--resume", action="store_true", help="inspect saved progress without writing")
    args = parser.parse_args()
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", args.feature):
        parser.error("expected a kebab-case feature id")
    try:
        if args.resume:
            resume(args.feature)
        else:
            scaffold(args.feature, args.dom, args.track_only)
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
