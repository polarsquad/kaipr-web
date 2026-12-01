from assemble_docs import assemble, rewrite_doc_links, rewrite_readme_links

GH = "https://github.com/polarsquad/kaipr"


def test_readme_docs_links_become_site_relative():
    assert rewrite_readme_links("[a](docs/architecture.md)") == "[a](architecture.md)"


def test_readme_docs_links_keep_anchors():
    assert (
        rewrite_readme_links("[a](docs/operations.md#pivot-recovery)")
        == "[a](operations.md#pivot-recovery)"
    )


def test_readme_image_links_become_site_relative():
    assert rewrite_readme_links("![l](docs/quickstart-demo.png)") == "![l](quickstart-demo.png)"


def test_readme_quickstart_link_becomes_site_relative():
    assert rewrite_readme_links("[q](QUICKSTART.md)") == "[q](quickstart.md)"


def test_readme_root_file_links_point_at_github():
    assert rewrite_readme_links("[l](LICENSE)") == f"[l]({GH}/blob/main/LICENSE)"
    assert rewrite_readme_links("[r](renovate.json5)") == f"[r]({GH}/blob/main/renovate.json5)"


def test_readme_external_and_anchor_links_untouched():
    text = "[f](https://fluxcd.io/) [m](mailto:x@y.z) [s](#quickstart)"
    assert rewrite_readme_links(text) == text


def test_doc_parent_file_links_point_at_github():
    assert rewrite_doc_links("[b](../bootstrap.toml)") == f"[b]({GH}/blob/main/bootstrap.toml)"
    assert rewrite_doc_links("[a](../AGENTS.md)") == f"[a]({GH}/blob/main/AGENTS.md)"


def test_doc_parent_directory_links_point_at_github_tree():
    assert rewrite_doc_links("[c](../bootstrap-rs/)") == f"[c]({GH}/tree/main/bootstrap-rs)"


def test_doc_sibling_links_untouched():
    text = "[o](./operations.md#pivot-recovery) [s](secrets.md) ![d](quickstart-demo.png) [x](#write-back)"
    assert rewrite_doc_links(text) == text


def test_assemble_builds_docs_dir(tmp_path):
    kaipr = tmp_path / "kaipr"
    (kaipr / "docs").mkdir(parents=True)
    (kaipr / "README.md").write_text("# kaipr\n[arch](docs/architecture.md) [l](LICENSE)\n")
    (kaipr / "QUICKSTART.md").write_text("# quick start\n![demo](docs/quickstart-demo.png)\n")
    (kaipr / "docs" / "architecture.md").write_text("# Architecture\n[b](../bootstrap.toml)\n")
    (kaipr / "docs" / "quickstart-demo.png").write_text("png")
    src = tmp_path / "src"
    (src / "assets" / "css").mkdir(parents=True)
    (src / "assets" / "css" / "kaipr.css").write_text(":root {}")
    out = tmp_path / "out"
    result = assemble(kaipr, src, out)
    names = sorted(p.name for p in result.iterdir())
    assert "index.md" in names
    assert "quickstart.md" in names
    assert "architecture.md" in names
    assert "quickstart-demo.png" in names
    assert (out / "index.md").read_text().endswith(f"[arch](architecture.md) [l]({GH}/blob/main/LICENSE)\n")
    assert "![demo](quickstart-demo.png)" in (out / "quickstart.md").read_text()
