"""Cross-skill keeps: discovery, handoff, evidence and browser behavior."""
import json
import os
import re
import runpy
import subprocess
import sys
from pathlib import Path

import pytest


SKILLS = Path(__file__).resolve().parents[1] / "skills"
FEATURE = SKILLS / "flow-coding-software-engineering/scripts/feature.py"
QUOTES = SKILLS / "flow-rsi/scripts/verify_quotes.py"
TESTING = SKILLS / "flow_coding_testing/scripts/main.py"


def cli(root, script, *args, ok=True):
    proc = subprocess.run([sys.executable, script, *args], cwd=root, capture_output=True, text=True)
    assert (proc.returncode == 0) == ok, proc.stdout + proc.stderr
    return proc.stdout if ok else proc.stderr + proc.stdout


def test_skill_entries_and_local_references():
    index = (SKILLS / "Index.md").read_text()
    routes = (SKILLS / "Agents.md").read_text()
    for catalog in (index, routes):
        for target in re.findall(r"\]\(([^()]+/SKILL\.md)\)", catalog):
            assert (SKILLS / target).is_file(), target
    for folder in SKILLS.iterdir():
        if not folder.is_dir() or folder.name.startswith((".", "_")):
            continue
        entry = folder / "SKILL.md"
        text = entry.read_text()
        header = text.split("---", 2)[1]
        assert f"name: {folder.name}" in header.splitlines(), entry
        assert "description:" in header, entry
        for catalog in (index, routes):
            assert f"({folder.name}/SKILL.md)" in catalog, entry
        for link in re.findall(r"\]\(([^):#\s]+)(?:#[^)]*)?\)", text):
            if link != "...":
                assert (folder / link).exists(), (entry, link)


def advance(folder, number, status="done"):
    stage, = (folder / "track").glob(f"{number:02}-*.md")
    stage.write_text(stage.read_text().replace("status: not_started", f"status: {status}"))


def test_new_session_resumes_or_rejects_broken_handoff(tmp_path):
    name = "edit-draft"
    folder = tmp_path / "features" / name
    cli(tmp_path, FEATURE, name, "--dom")
    assert (folder / "demo.html").exists()
    assert "test.fixme(" in (folder / "test_edit_draft_e2e.spec.ts").read_text()
    advance(folder, 1)
    advance(folder, 2)
    args = (tmp_path, FEATURE, name, "--resume")
    assert "unfinished contract" in cli(*args, ok=False)
    for file in ("Index.md", "spec.md", "acceptance.md"):
        (folder / file).write_text("看得见的草稿 → 跨过刷新 → 仍能修改正文")
    cli(tmp_path, FEATURE, name, "--dom", ok=False)
    next_stage = json.loads(cli(*args))["next"]
    assert next_stage["stage"] == "plan"
    path = tmp_path / next_stage["path"]
    path.write_text(path.read_text().replace("status: not_started", "status: blocked"))
    assert json.loads(cli(*args))["next"]["status"] == "blocked"
    advance(folder, 4)
    assert "advanced before plan" in cli(*args, ok=False)
    path.write_text(path.read_text().replace("status: blocked", "status: done"))
    advance(folder, 5)
    assert "test placeholder" in cli(*args, ok=False)


def test_no_dom_and_illegal_skip(tmp_path):
    cli(tmp_path, FEATURE, "file-export", "--no-dom")
    folder = tmp_path / "features/file-export"
    assert not list(folder.glob("*.spec.ts")) and not (folder / "demo.html").exists()
    advance(folder, 1, "skipped")
    assert "illegal skip" in cli(tmp_path, FEATURE, "file-export", "--resume", ok=False)


def test_duplicate_or_missing_stage(tmp_path):
    folder = tmp_path / "features/legacy"
    folder.mkdir(parents=True)
    args = (tmp_path, FEATURE, "legacy", "--resume")
    assert "missing or ambiguous" in cli(*args, ok=False)
    cli(tmp_path, FEATURE, "legacy", "--track-only")
    assert json.loads(cli(*args))["next"]["stage"] == "classify"
    (folder / "track/01-copy.md").touch()
    assert "missing or ambiguous" in cli(*args, ok=False)


def test_quote_order_and_section_boundary(tmp_path):
    (tmp_path / "draft").write_text("「先验证……后交付」")
    source = tmp_path / "source"
    args = (tmp_path, QUOTES, "--target", "draft", "--corpus", "source", "--json")
    source.write_text("后交付，先验证")
    assert json.loads(cli(*args, ok=False))["misses"]
    source.write_text("先验证，再复核，后交付")
    assert json.loads(cli(*args))["misses"] == []
    assert "--to not found" in cli(*args, "--to", "不存在", ok=False)


@pytest.mark.parametrize("number", ["-5%", "1.5%", "15%"])
def test_ellipsis_cannot_strip_part_of_number(tmp_path, number):
    (tmp_path / "draft").write_text("「本周……5%」")
    source = tmp_path / "source"
    source.write_text(f"本周收益率为{number}")
    args = (tmp_path, QUOTES, "--target", "draft", "--corpus", "source", "--json")
    assert json.loads(cli(*args, ok=False))["misses"]
    source.write_text(f"本周收益率为{number}，目标为5%")
    assert json.loads(cli(*args))["misses"] == []


def test_guide_cannot_report_unobserved_completion():
    run = runpy.run_path(str(TESTING))["run"]
    assert not run(action="report_completion")["success"]
    assert not run(action="run_self_healing_loop")["executed"]


def test_quote_diagnostics(tmp_path):
    cli(tmp_path, SKILLS.parent / "evals/probe_quotes.py")


def test_real_browser_continuation_and_failures(tmp_path):
    if not os.environ.get("GITHUB_ACTIONS"):
        pytest.importorskip("playwright.async_api")
    run = runpy.run_path(str(TESTING))["run"]
    page = tmp_path / "draft.html"
    page.write_text("""
        <button id="save" onclick="sessionStorage.saved='yes'">Save</button>
        <script>
        if (sessionStorage.saved) {
          document.body.innerHTML = `<button id="edit" onclick="this.id='edited'">Edit</button>`;
        }
        </script>""")

    def probe(*steps):
        return run(action="run_playwright", url=page.as_uri(),
                   screenshot_path=str(tmp_path / "result.png"), steps=list(steps))

    result = probe({"action": "click", "selector": "#save"}, {"action": "reload"},
                   {"action": "click", "selector": "#edit"}, {"action": "wait", "selector": "#edited"})
    assert result["success"], result["errors"]
    for step in ({"action": "not_a_step"}, {"action": "click", "selector": "["}):
        result = probe(step, {"action": "reload"})
        assert not result["success"] and result["errors"] and result["screenshot_taken"]
        assert len(result["steps_executed"]) == 1
        assert result["steps_executed"][0]["status"] == "failed"
