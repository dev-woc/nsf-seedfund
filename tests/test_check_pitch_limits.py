from pathlib import Path

from check_pitch_limits import check_file, main


def _write_pitch(tmp_path: Path, body: str) -> Path:
    pitches = tmp_path / "docs" / "pitches"
    pitches.mkdir(parents=True)
    path = pitches / "demo.md"
    path.write_text(body, encoding="utf-8")
    return path


def test_section_at_limit_passes(tmp_path):
    body = "# Technology Innovation\n\n" + "a" * 3500 + "\n"
    path = _write_pitch(tmp_path, body)
    assert check_file(path) == []


def test_technology_innovation_over_limit_fails(tmp_path):
    path = tmp_path / "demo.md"
    path.write_text("# Technology Innovation\n\n" + "a" * 3501 + "\n", encoding="utf-8")
    violations = check_file(path)
    assert len(violations) == 1
    assert "technology innovation" in violations[0]


def test_technical_objectives_over_limit_fails(tmp_path):
    path = tmp_path / "demo.md"
    path.write_text(
        "# Technical Objectives and Challenges\n\n" + "a" * 3501 + "\n", encoding="utf-8"
    )
    violations = check_file(path)
    assert len(violations) == 1
    assert "technical objectives and challenges" in violations[0]


def test_market_opportunity_over_limit_fails(tmp_path):
    path = tmp_path / "demo.md"
    path.write_text("# Market Opportunity\n\n" + "a" * 1751 + "\n", encoding="utf-8")
    violations = check_file(path)
    assert len(violations) == 1
    assert "market opportunity" in violations[0]


def test_company_and_team_over_limit_fails(tmp_path):
    path = tmp_path / "demo.md"
    path.write_text("# Company and Team\n\n" + "a" * 1751 + "\n", encoding="utf-8")
    violations = check_file(path)
    assert len(violations) == 1
    assert "company and team" in violations[0]


def test_ampersand_and_and_headings_both_recognised(tmp_path):
    path = tmp_path / "demo.md"
    path.write_text(
        "# Technical Objectives & Challenges\n\n" + "a" * 10 + "\n", encoding="utf-8"
    )
    assert check_file(path) == []


def test_html_comments_not_counted(tmp_path):
    path = tmp_path / "demo.md"
    body = "# Market Opportunity\n\n" + "a" * 1750 + "<!-- " + "b" * 5000 + " -->\n"
    path.write_text(body, encoding="utf-8")
    assert check_file(path) == []


def test_main_returns_zero_when_no_pitch_files(tmp_path, monkeypatch, capsys):
    (tmp_path / "docs" / "pitches").mkdir(parents=True)
    import check_pitch_limits

    monkeypatch.setattr(
        check_pitch_limits, "__file__", str(tmp_path / "scripts" / "check_pitch_limits.py")
    )
    assert main([]) == 0
    assert "no pitch files found" in capsys.readouterr().out
