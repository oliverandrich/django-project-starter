"""What the release-notes task prints as the notes of a GitHub release."""

import subprocess
import sys

import pytest
from conftest import REPO_ROOT

SCRIPT = REPO_ROOT / "template_tests" / "tasks" / "release-notes"

CHANGELOG = """# Changelog

## [Unreleased]

### Fixed

- Something pending.

## [0.11.0] - 2026-12-12

### Changed

- The worker runs the scheduler.

### Upgrading

- Run `mise run migrate`.

## [0.10.0] - 2026-12-05

### Added

- Passkeys.

[Unreleased]: https://github.com/owner/repo/compare/0.11.0...HEAD
[0.11.0]: https://github.com/owner/repo/compare/0.10.0...0.11.0
"""


@pytest.fixture
def run(tmp_path):
    changelog = tmp_path / "CHANGELOG.md"
    changelog.write_text(CHANGELOG, encoding="utf-8")

    def run(version):
        return subprocess.run(
            [sys.executable, SCRIPT, version, "--changelog", changelog],
            capture_output=True,
            text=True,
            check=False,
        )

    return run


def test_prints_every_part_of_the_section_without_its_heading(run):
    result = run("0.11.0")
    assert result.returncode == 0
    assert result.stdout == (
        "### Changed\n\n- The worker runs the scheduler.\n\n"
        "### Upgrading\n\n- Run `mise run migrate`.\n"
    )


def test_the_last_section_ends_before_the_link_definitions(run):
    assert run("0.10.0").stdout == "### Added\n\n- Passkeys.\n"


@pytest.mark.parametrize("version", ["0.12.0", "0.1", "0.11"])
def test_a_version_without_a_section_fails(run, version):
    result = run(version)
    assert result.returncode == 1
    assert result.stdout == ""
    assert f"no section for {version}" in result.stderr


def test_the_task_is_executable():
    assert SCRIPT.stat().st_mode & 0o111
