"""Template pages whose names Trellis renders with a built-in are skipped."""
from mw2wm.__main__ import main


def _wiki(tmp_path):
    src = tmp_path / "input" / "pages"
    (src / "Template").mkdir(parents=True)
    (src / "Main").mkdir()
    (src / "Template" / "Hatnote.wikitext").write_text("{{#invoke:Hatnote|hatnote}}")
    (src / "Template" / "Ship box.wikitext").write_text("<div>{{{1}}}</div>")
    (src / "Main" / "Harbor Watch.wikitext").write_text(
        "{{Hatnote|Not the lighthouse.}}\nThe harbor.")
    return tmp_path / "input", tmp_path / "out"


def test_builtin_template_page_is_skipped_and_reported(tmp_path, capsys):
    inp, out = _wiki(tmp_path)
    assert main(["build", str(inp), str(out)]) == 0
    assert not (out / "templates" / "hatnote.wm").exists()
    assert (out / "templates" / "ship-box.wm").exists()
    # Calls are untouched: Trellis's built-in renders them.
    page = (out / "pages" / "harbor_watch.wm").read_text()
    assert '{{hatnote\n  "Not the lighthouse."\n}}' in page
    report = (out / "CONVERSION.md").read_text()
    assert "trellis-builtin" in report and "hatnote" in report
    assert "Skipped 1 template pages that Trellis provides" in capsys.readouterr().out


def test_keep_builtin_templates_writes_them(tmp_path):
    inp, out = _wiki(tmp_path)
    assert main(["build", str(inp), str(out), "--keep-builtin-templates"]) == 0
    assert (out / "templates" / "hatnote.wm").exists()


def test_rerun_removes_an_old_copy_and_clean_templates_are_checked(tmp_path):
    inp, out = _wiki(tmp_path)
    (src_nested := inp / "pages" / "Template" / "Old").mkdir()
    (src_nested / "Trim.wikitext").write_text("{{{1}}}")
    clean = tmp_path / "clean-templates"
    clean.mkdir()
    (clean / "coord.wm").write_text("---\ntitle: coord\n---\n")
    (clean / "ship-box.wm").write_text("---\ntitle: ship-box\n---\nclean\n")
    assert main(["build", str(inp), str(out), "--keep-builtin-templates"]) == 0
    assert (out / "templates" / "hatnote.wm").exists()
    assert (out / "templates" / "coord.wm").exists()
    assert main(["build", str(inp), str(out)]) == 0
    assert not (out / "templates" / "hatnote.wm").exists()
    assert not (out / "templates" / "coord.wm").exists()
    assert not list((out / "templates").rglob("trim.wm"))
    assert (out / "templates" / "ship-box.wm").read_text().endswith("clean\n")
    report = (out / "CONVERSION.md").read_text()
    assert "clean-templates / coord.wm" in report
