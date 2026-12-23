# CLAUDE.md

@template/AGENTS.md.jinja

The import above describes the project this template generates. Its `<package>` is
`template/{{ project_name }}/` here. The rest of this file concerns the template repository.

## Working on the template itself

This repository is a [Copier](https://copier.readthedocs.io/) template.

- `copier.yml` holds the questions: `project_name`, `database`, `background_tasks`, `login`,
  `account_identity`, `docker`, `live_updates`, `daisy_ui`, `license`, `author` and `copyright_year`.
  `account_identity` is asked only with `login=["passkey"]`; passkeys exclude every other method.
  `live_updates` is asked only with `database=postgresql`; SQLite has no LISTEN/NOTIFY.
  `login` is a multiselect; templates test it with `{% if "magic_link" in login %}`.
- `site_url` in `copier.yml` is computed from `login` and never asked (`when: false`).
  Templates test it for `SITE_URL` and its check, not the login method itself.
- `login_view` is computed likewise: true for any login method but passkeys.
  It gates the project's own `login.py`, its template and its catalogue entries.
- `template/` holds the generated project. Nothing outside it reaches a project.
- `_tasks` in `copier.yml` runs `.mise/tasks/license --fix` after generation, unless proprietary.
  Copier needs `--trust` for that, and the template tests pass `unsafe=True`.
  Template files therefore carry no SPDX line themselves.
- `licenses/<license>.txt` holds the license texts. The LICENSE template includes the chosen one.
- `_skip_if_exists` lists files a project owns after generation, such as `README.md`.
  `copier update` never touches them.
- Copier renders only files ending in `.jinja` and drops the suffix. Every other file is copied
  unchanged, so Django templates keep their own `{{ }}` and `{% %}`.
- A `.jinja` file that contains Django template syntax wraps it in `{% raw %}`, as
  `AGENTS.md.jinja` does.
- `trim_blocks` is on: a line that holds only `{% if %}` or `{% endif %}` disappears.
- A file that exists only with an answer has a conditional name, such as
  `{% if live_updates %}events.py{% endif %}`.
- `CHANGELOG.md` describes changes in a generated project.
  A commit that changes one adds its entry under `[Unreleased]`.
  A release moves the entries into a section with the tag's name.
  `mise run release-notes <version>` prints that section.

`mise run test-template` generates projects through Copier's Python API and checks them.
`mise run lint` runs ruff on `template_tests/` and on the plain Python files under `template/`.
The `.jinja` files are not valid Python, so ruff and ty check them only in a
generated project. The template workflow does that for nine answer combinations: all on,
all off, each part except `daisy_ui` alone, SQLite, and passkeys with `email` and `configurable`.
`docker` stays on in every combination but all off.
The all-on, SQLite and passkey `email` combinations also build the image and run `docker/smoke-test.sh`.

Workflows:

- `template/.github/workflows/` holds the generated project's `ci.yml` and, with `docker`, its `release.yml`.
- `.github/workflows/template.yml` tests this repository and stays here.
- `.github/workflows/release.yml` creates the GitHub release for a version tag such as `0.17.0`.
  It runs no tests, so tag only a commit on which `template.yml` passed.
  A version without a section in `CHANGELOG.md` fails.

## Template usage

README.md documents `copier copy` and `copier update`.
