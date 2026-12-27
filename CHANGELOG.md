# Changelog

All notable changes to this template are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project adheres to
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

The entries describe what changes in a generated project after `uvx copier update --trust`.
A version that asks something of the project says so under **Upgrading**.
Changes to the template repository itself, such as its own CI, are left out.

## [Unreleased]

## [0.20.0] - 2026-12-27

### Changed

- With `account_identity=configurable`, settings.py validates `ACCOUNT_IDENTITY` itself.
  A wrong value stops the settings from loading.
- `HealthMiddleware` builds on Django's `MiddlewareMixin`.
  Under ASGI, each request takes one more hop into a thread.

### Removed

- The system check `settings.E005`.

### Fixed

- A variable set in the shell wins over `.env`, as in `DEBUG=false mise run runserver`.
  mise no longer loads `.env`; settings.py reads it.
- A form that htmx sends passes the CSRF check after a sign-in in another tab.
  `csrf.js` removes the field `csrfmiddlewaretoken`, which Django prefers to the header.
- Media files are served again with servestatic 4.5.2, which needs django-static-bundle 0.1.1.

### Upgrading

- Move variables for uv, mise or your own task scripts from `.env` to `[env]` in `mise.toml` or to the shell.
  Only Django still reads `.env`.
- Keep secrets out of `mise.toml`, which git tracks.
  Set them in the shell or in `mise.local.toml`, and add that file to `.gitignore`.
- A shell with mise activated no longer has the variables of `.env`, such as `DATABASE_URL` for `psql`.

## [0.19.0] - 2026-12-26

### Changed

- [lucide](https://pypi.org/project/lucide/) replaces heroicons, also in the template builtins.
  Templates show an icon with `{% lucide "house" size=20 %}`.
- Blank lines separate the steps of functions. The code does the same as before.

### Upgrading

- Replace the tags `{% heroicon_outline %}`, `{% heroicon_solid %}`, `{% heroicon_mini %}` and `{% heroicon_micro %}`.
  Lucide names some icons differently; [lucide.dev](https://lucide.dev/icons/) lists them.
- To keep heroicons, add the package and its template builtin to your project again.

## [0.18.0] - 2026-12-24

### Changed

- [django-granian-asgi](https://github.com/oliverandrich/django-granian-asgi) brings `runserver` and `runprodserver`, both on granian.
  `mise run runserver` works as before, without Daphne and its dependencies.
- `manage.py runprodserver` replaces `manage.py serve`; the Docker image starts it.

### Removed

- `manage.py serve`, its option `--reload` included.

### Upgrading

- Replace `manage.py serve` in your own scripts and service files with `manage.py runprodserver`.

## [0.17.0] - 2026-12-23

### Changed

- [django-static-bundle](https://github.com/oliverandrich/django-static-bundle) hashes, compresses and serves static files, and serves media.
  It replaces `<package>/file_serving.py` and, with passkeys, `<package>/storage.py`.
- Media carries `Cache-Control: no-cache`, so a replaced upload shows at once.

### Fixed

- An empty `MEDIA_ROOT` counts as unset.
  It named the project directory before, so `/media/` could serve `.env`.

### Upgrading

- Changes of your own to `file_serving.py` or `storage.py` have to move.
  `wrap()` in `asgi.py` takes `media`, `media_max_age` and `immutable`; the storage takes its options in `STORAGES`.

## [0.16.0] - 2026-12-22

### Added

- With passkeys, the task `prune_account_links` deletes expired invitations and address requests hourly.
  Without `background_tasks`, `AGENTS.md` names the calls to run.

### Changed

- Passkey projects require django-ithibati 0.2.0.
- The sign-in button is disabled and dimmed until a press works.

### Upgrading

- With passkeys, run `mise run migrate`: django-ithibati 0.2.0 brings a migration.

## [0.15.0] - 2026-12-20

### Changed

- `mise run runserver` serves ASGI through Daphne, with Tailwind and the worker.
  Live updates work there, and `breakpoint()` stops in the terminal.

### Removed

- The tasks `mise run debugserver` and `mise run serve`.
  `manage.py serve` still starts granian, as in production.

## [0.14.0] - 2026-12-20

### Added

- With live updates, `StreamPositionMiddleware` and `sse_scripts` deliver events sent while a page loads.
  A failed first connect is retried.

### Changed

- Live updates require django-pg-sse 0.9.0, which refuses a stream under WSGI.

### Upgrading

- Open streams with `sse_attrs` instead of a bare `hx-sse:connect` URL.
  The bare URL loses events sent while the page loads.

## [0.13.1] - 2026-12-19

### Fixed

- `mise run test-browser` builds `tailwind.css` first, so layout tests also pass in CI.

## [0.13.0] - 2026-12-19

### Added

- `assets/favicon.svg`, a generic icon to replace.
- `BrowserTestCase.new_page()` opens further pages with the same checks.

### Changed

- The infrastructure tests use a page of their own from `tests/urls.py`.
  They no longer fail in a project that changes `/`.
- `mise run shell` runs Django's own shell.

### Removed

- django-extensions.

### Fixed

- A rebuilt `tailwind.css` shows on the next reload in development.
- Browser tests no longer hang on a page with a stream.

### Upgrading

- A project that uses django-extensions adds it to its dependencies and `INSTALLED_APPS`.

## [0.12.0] - 2026-12-19

### Changed

- django-stubs replaces django-types.
- Live updates require django-pg-sse 0.7.0, which adds `broadcast(..., immediate=True)`.
- pre-commit skips django-upgrade's `model_field_choices` fixer, whose result ty rejects.

### Upgrading

- `get_user_model()` returns `type[AbstractBaseUser]` under django-stubs.
  Import the project's `User` directly where ty reports missing attributes.

## [0.11.0] - 2026-12-13

### Changed

- The project version comes from the git tag through hatch-vcs.
  `<package>.__version__` reads the package metadata.

### Upgrading

- Tag the current version, such as `v1.2.0`. Without a tag the version is `0.0.0`.

## [0.10.0] - 2026-12-13

### Added

- The login method `passkey` through [django-ithibati](https://github.com/oliverandrich/django-ithibati).
  Accounts join by invitation. It excludes every other login method.
- The question `account_identity`: accounts by username, by email address, or chosen at setup.

## [0.9.1] - 2026-12-12

### Fixed

- `migrate` no longer stops when another schedule holds the name of a default task.

## [0.9.0] - 2026-12-12

### Changed

- django-periodic-tasks replaces django-crontask.
  Schedules are database rows, edited in the admin; `<package>/schedules.py` lists the defaults.
- `manage.py worker` also runs the scheduler.

### Removed

- The separate scheduler process, `mise run scheduler` and `<package>/scheduler_lock.py`.

### Upgrading

- Replace each `@cron` decorator with an entry in `<package>/schedules.py`, then run `mise run migrate`.
- Remove the scheduler process from the deployment.

## [0.8.1] - 2026-12-06

### Fixed

- Media carries `nosniff` and a sandboxing Content Security Policy, so an uploaded SVG or HTML file runs no script.
- A media file whose name looks hashed is no longer cached as immutable.

## [0.8.0] - 2026-12-06

### Added

- servestatic serves static files and media in production, with compression and `ETag`.
- `MEDIA_ROOT` comes from the environment.

### Changed

- The Docker image keeps uploads in the volume `/data`, at `/data/media`.

### Fixed

- Data migrations that use the cache run on a fresh database.

### Upgrading

- Mount a named volume at `/data`, or uploads stay in an anonymous volume of the container.

## [0.7.1] - 2026-12-05

### Changed

- djade checks templates for Django 6.1.

## [0.7.0] - 2026-12-05

### Added

- `mise run check` runs ruff and ty without pre-commit.

### Changed

- ty replaces basedpyright.
- ruff runs from `uv.lock`, in pre-commit as well.
- daisyUI loads as a plugin of the official Tailwind CLI instead of tailwind-cli-extra.

## [0.6.3] - 2026-11-28

### Security

- Live updates require django-pg-sse 0.5.0.
  Before, any database role could close streams through a forged `NOTIFY`.

## [0.6.2] - 2026-11-22

### Added

- `DEFAULT_FROM_EMAIL` and `SERVER_EMAIL` come from the environment and win over the parameters of `EMAIL_URL`.
- TOML files get a license marker.

## [0.6.1] - 2026-11-22

### Added

- `[tool.license] extra-paths` in `pyproject.toml` adds paths to the license check.

### Fixed

- The license task leaves out files that git ignores and no longer breaks a template comment.

## [0.6.0] - 2026-11-22

### Added

- Source files name their license in an SPDX line; `mise run license --fix` adds it, and pre-commit checks it.

### Upgrading

- `copier copy` and `copier update` need `--trust`, since Copier runs the license task.

## [0.5.0] - 2026-11-22

### Added

- The question `database`: PostgreSQL or SQLite.
- The question `docker`, a Compose example and a smoke test in CI.
- A version tag publishes the Docker image to ghcr.io.
- A Content Security Policy, enforced outside `DEBUG` and reported in `DEBUG`.
- Playwright browser tests with `mise run test-browser`.
- System checks for `SECRET_KEY`, `ALLOWED_HOSTS`, `SITE_URL` and the Entra variables.

### Changed

- Outside `DEBUG`, cookies are secure and plain HTTP redirects to HTTPS.
  `SECURE_HSTS_SECONDS` turns on HSTS.

### Fixed

- Forms work behind a proxy that terminates TLS.
- The Microsoft login link leaves the page for the sign-in.
- The image builds without `SECRET_KEY`.

### Upgrading

- The proxy must send `X-Forwarded-Proto` and be the only way to reach the app.
- Move inline scripts into files, since the Content Security Policy blocks them.
- Sessions that began with a magic link end once.

## [0.4.3] - 2026-11-21

### Changed

- `AGENTS.md` explains the blank page after a refused stream topic in `DEBUG`.

## [0.4.2] - 2026-11-21

### Fixed

- Streams open reliably, since htmx and hx-sse load without `defer`.

## [0.4.1] - 2026-11-20

### Changed

- `EMAIL_URL` configures email through Django's `MAILERS`.

### Fixed

- `mise run bootstrap` migrates the database.

## [0.4.0] - 2026-11-20

### Added

- The question `daisy_ui`, off by default. The login pages use plain Tailwind.

### Upgrading

- A project that uses daisyUI classes answers `daisy_ui=true`.

## [0.3.0] - 2026-11-20

### Added

- The questions `license`, `author` and `copyright_year`: MIT, AGPL-3.0-or-later or proprietary.

### Upgrading

- The license defaults to MIT. A run with `--defaults` needs `--data author=...`.

## [0.2.0] - 2026-11-19

### Added

- `fail_stale_tasks` marks tasks that a killed worker left `RUNNING` as `FAILED`.
  `TASKS_STALE_AFTER_MINUTES` sets the limit.

## [0.1.2] - 2026-11-19

### Fixed

- `copier update` leaves the project's `README.md` alone.

## [0.1.1] - 2026-11-19

### Fixed

- Only projects with a login contain the translations of the login pages.

## [0.1.0] - 2026-11-19

The first version as a Copier template, with optional background tasks, login and live updates.
The tag `sqlite-final` marks the last `startproject` template with SQLite as the default database.

[Unreleased]: https://github.com/oliverandrich/django-project-starter/compare/0.20.0...HEAD
[0.20.0]: https://github.com/oliverandrich/django-project-starter/compare/0.19.0...0.20.0
[0.19.0]: https://github.com/oliverandrich/django-project-starter/compare/0.18.0...0.19.0
[0.18.0]: https://github.com/oliverandrich/django-project-starter/compare/0.17.0...0.18.0
[0.17.0]: https://github.com/oliverandrich/django-project-starter/compare/0.16.0...0.17.0
[0.16.0]: https://github.com/oliverandrich/django-project-starter/compare/0.15.0...0.16.0
[0.15.0]: https://github.com/oliverandrich/django-project-starter/compare/0.14.0...0.15.0
[0.14.0]: https://github.com/oliverandrich/django-project-starter/compare/0.13.1...0.14.0
[0.13.1]: https://github.com/oliverandrich/django-project-starter/compare/0.13.0...0.13.1
[0.13.0]: https://github.com/oliverandrich/django-project-starter/compare/0.12.0...0.13.0
[0.12.0]: https://github.com/oliverandrich/django-project-starter/compare/0.11.0...0.12.0
[0.11.0]: https://github.com/oliverandrich/django-project-starter/compare/0.10.0...0.11.0
[0.10.0]: https://github.com/oliverandrich/django-project-starter/compare/0.9.1...0.10.0
[0.9.1]: https://github.com/oliverandrich/django-project-starter/compare/0.9.0...0.9.1
[0.9.0]: https://github.com/oliverandrich/django-project-starter/compare/0.8.1...0.9.0
[0.8.1]: https://github.com/oliverandrich/django-project-starter/compare/0.8.0...0.8.1
[0.8.0]: https://github.com/oliverandrich/django-project-starter/compare/0.7.1...0.8.0
[0.7.1]: https://github.com/oliverandrich/django-project-starter/compare/0.7.0...0.7.1
[0.7.0]: https://github.com/oliverandrich/django-project-starter/compare/0.6.3...0.7.0
[0.6.3]: https://github.com/oliverandrich/django-project-starter/compare/0.6.2...0.6.3
[0.6.2]: https://github.com/oliverandrich/django-project-starter/compare/0.6.1...0.6.2
[0.6.1]: https://github.com/oliverandrich/django-project-starter/compare/0.6.0...0.6.1
[0.6.0]: https://github.com/oliverandrich/django-project-starter/compare/0.5.0...0.6.0
[0.5.0]: https://github.com/oliverandrich/django-project-starter/compare/0.4.3...0.5.0
[0.4.3]: https://github.com/oliverandrich/django-project-starter/compare/0.4.2...0.4.3
[0.4.2]: https://github.com/oliverandrich/django-project-starter/compare/0.4.1...0.4.2
[0.4.1]: https://github.com/oliverandrich/django-project-starter/compare/0.4.0...0.4.1
[0.4.0]: https://github.com/oliverandrich/django-project-starter/compare/0.3.0...0.4.0
[0.3.0]: https://github.com/oliverandrich/django-project-starter/compare/0.2.0...0.3.0
[0.2.0]: https://github.com/oliverandrich/django-project-starter/compare/0.1.2...0.2.0
[0.1.2]: https://github.com/oliverandrich/django-project-starter/compare/0.1.1...0.1.2
[0.1.1]: https://github.com/oliverandrich/django-project-starter/compare/0.1.0...0.1.1
[0.1.0]: https://github.com/oliverandrich/django-project-starter/releases/tag/0.1.0
