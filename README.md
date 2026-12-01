# kaipr-web

Documentation website for [kaipr](https://github.com/polarsquad/kaipr),
served from GitHub Pages at <https://polarsquad.github.io/kaipr-web>.

This repository contains no documentation prose. The content is the
`README.md`, `QUICKSTART.md`, and `docs/` directory of `polarsquad/kaipr`,
pinned as the git submodule `deps/kaipr` and bumped by Renovate.
`tools/assemble_docs.py` copies that content into `build/docs/`, rewriting
repository-relative links, and MkDocs Material renders it with the kaipr
blue colour scheme. A GitHub Actions workflow builds the site on every push
to `main` and deploys it to GitHub Pages. The Dockerfile builds the site and
serves it from `nginx-unprivileged` on port 8080 for local development.

## Local development

```sh
git submodule update --init
uv sync
uv run pytest
uv run python tools/assemble_docs.py
uv run mkdocs serve          # http://127.0.0.1:8000
docker build -t kaipr-web:dev .
docker run --rm -p 8080:8080 kaipr-web:dev
```

## Publishing

The `deploy-pages.yml` workflow builds the site on every push to `main` and
deploys it to GitHub Pages (`polarsquad.github.io/kaipr-web`; Pages source is
the GitHub Actions workflow, enabled in the repository Pages settings).
The Dockerfile is the local-development path only; the image is not
published to a registry.
