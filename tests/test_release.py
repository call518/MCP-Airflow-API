"""Verify release artifact checks and publication without remote writes."""

import io
import json
import tarfile
import zipfile
from pathlib import Path

import pytest

from scripts.check_release import check_release, release_version
from scripts import publish_release as publisher


@pytest.mark.parametrize("tag", ["0.0.0", "3.7.0", "10.20.30"])
def test_release_version(tag: str) -> None:
    assert release_version(tag) == tag


@pytest.mark.parametrize(
    "tag",
    [
        "invalid", "3.7", "3.07.0", "3.7.0+local", "v3.7.0",
        "3.7.0rc1", "3.7.0a1", "3.7.0b1", "3.7.0.1", "3..0",
    ],
)
def test_invalid_release_version(tag: str) -> None:
    with pytest.raises(ValueError):
        release_version(tag)


def test_artifact_versions(tmp_path: Path) -> None:
    metadata = b"Name: mcp-airflow-api\nVersion: 3.7.0\n"
    with zipfile.ZipFile(tmp_path / "package.whl", "w") as archive:
        archive.writestr("package.dist-info/METADATA", metadata)
    with tarfile.open(tmp_path / "package.tar.gz", "w:gz") as archive:
        info = tarfile.TarInfo("package/PKG-INFO")
        info.size = len(metadata)
        archive.addfile(info, io.BytesIO(metadata))
    check_release("3.7.0", tmp_path)
    with pytest.raises(ValueError, match="expected mcp-airflow-api"):
        check_release("3.7.1", tmp_path)


@pytest.mark.parametrize("previous", [None, "3.6.9"])
def test_release_notes(monkeypatch: pytest.MonkeyPatch, previous: str | None) -> None:
    calls = []

    def command(*args: str) -> str:
        calls.append(args)
        if args[1] == "rev-parse":
            return "base" if "3.6.9" in args[-1] else "current"
        if args[1] == "log":
            return "abcdef123\0" "0\0Fix bug\n\nBody with ``` and $(command)\n\0"
        return ""

    monkeypatch.setattr(publisher, "command", command)
    notes = publisher.release_notes("call518/MCP-Airflow-API", "3.7.0", previous)
    assert "Fix bug\n\nBody with ``` and $(command)" in notes
    assert "````text" in notes
    assert ("Full Changelog" in notes) == bool(previous)
    assert calls[-1][-2] == ("base..current" if previous else "current")


def fake_log(monkeypatch: pytest.MonkeyPatch, log: str) -> list[tuple[str, ...]]:
    """Answer rev-parse and merge-base with fixed values and git log with log."""
    calls = []

    def command(*args: str) -> str:
        calls.append(args)
        return log if args[1] == "log" else "current"

    monkeypatch.setattr(publisher, "command", command)
    return calls


def test_release_notes_list_commits_newest_first(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    calls = fake_log(monkeypatch, "bbbbbbb2\0" "2\0Newer\0aaaaaaa1\0" "1\0Older\0")
    notes = publisher.release_notes("call518/MCP-Airflow-API", "3.7.0", "3.6.9")
    assert "--reverse" not in calls[-1]
    assert "--topo-order" in calls[-1]
    assert notes.index("Newer") < notes.index("Older")


def test_release_notes_show_author_date_in_utc(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    # 1765411326 is 2025-12-11 00:02:06 UTC; output must not depend on local TZ.
    calls = fake_log(monkeypatch, "abcdef123\0" "1765411326\0Fix\0")
    notes = publisher.release_notes("call518/MCP-Airflow-API", "3.7.0", "3.6.9")
    assert "%at" in next(a for a in calls[-1] if a.startswith("--format"))
    assert "/commit/abcdef123)\n2025-12-11 00:02:06 UTC\n\n```text\nFix\n" in notes


@pytest.mark.parametrize("existing", [False, True])
def test_publish_release(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, existing: bool
) -> None:
    created = []
    asset = tmp_path / "mcp-airflow-api-3.7.0.mcpb"
    asset.write_bytes(b"bundle")

    def command(*args: str) -> str:
        if args[:2] == ("git", "rev-parse"):
            return "current"
        if args[:2] == ("gh", "api"):
            if "--paginate" in args:
                releases = [{"tag_name": "3.7.0", "draft": False}] if existing else []
                return json.dumps([releases])
            return "current"
        if args[:3] == ("gh", "release", "create"):
            created.append(args)
            assert Path(args[args.index("--notes-file") + 1]).read_text() == "notes"
        return ""

    monkeypatch.setattr(publisher, "command", command)
    monkeypatch.setattr(publisher, "release_notes", lambda *args: "notes")
    publisher.publish_release("call518/MCP-Airflow-API", "3.7.0", [asset])
    assert len(created) == (0 if existing else 1)
    if created:
        assert "--prerelease" not in created[0]
        assert str(asset) in created[0]


def test_publish_release_rejects_missing_asset(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.setattr(
        publisher,
        "command",
        lambda *args: json.dumps([[]]) if "--paginate" in args else "current",
    )
    monkeypatch.setattr(publisher, "release_notes", lambda *args: "notes")
    with pytest.raises(ValueError, match="Release assets do not exist"):
        publisher.publish_release(
            "call518/MCP-Airflow-API", "3.7.0", [tmp_path / "missing.mcpb"]
        )
