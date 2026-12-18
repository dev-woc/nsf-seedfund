from check_md_links import check_file


def test_valid_relative_link_passes(tmp_path):
    (tmp_path / "target.md").write_text("target\n", encoding="utf-8")
    path = tmp_path / "doc.md"
    path.write_text("[link](target.md)\n", encoding="utf-8")
    assert check_file(path, tmp_path) == []


def test_missing_link_target_fails(tmp_path):
    path = tmp_path / "doc.md"
    path.write_text("[link](missing.md)\n", encoding="utf-8")
    violations = check_file(path, tmp_path)
    assert len(violations) == 1
    assert "missing.md" in violations[0]


def test_http_and_anchor_links_ignored(tmp_path):
    path = tmp_path / "doc.md"
    path.write_text(
        "[site](https://example.com/x)\n[anchor](#section)\n", encoding="utf-8"
    )
    assert check_file(path, tmp_path) == []


def test_link_inside_code_fence_ignored(tmp_path):
    path = tmp_path / "doc.md"
    path.write_text(
        "```\n[link](missing.md)\n```\n",
        encoding="utf-8",
    )
    assert check_file(path, tmp_path) == []
