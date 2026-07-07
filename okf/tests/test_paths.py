from __future__ import annotations

import pytest

from reference_agent.bundle.paths import (
    concept_id_to_path,
    parse_concept_id,
    path_to_concept_id,
)


def test_parse_concept_id_splits_slash_separated_segments():
    assert parse_concept_id("datasets/sales") == ("datasets", "sales")
    assert parse_concept_id("/tables/events_/") == ("tables", "events_")


def test_concept_id_to_path_appends_markdown_suffix(tmp_path):
    assert concept_id_to_path(tmp_path, ("tables", "users")) == (
        tmp_path / "tables" / "users.md"
    )


def test_path_to_concept_id_removes_bundle_root_and_markdown_suffix(tmp_path):
    path = tmp_path / "references" / "metrics" / "dau.md"

    assert path_to_concept_id(tmp_path, path) == ("references", "metrics", "dau")


@pytest.mark.parametrize(
    "concept_id",
    [
        "",
        "../secrets",
        "tables/user name",
        "tables/@users",
    ],
)
def test_parse_concept_id_rejects_empty_or_invalid_segments(concept_id):
    with pytest.raises(ValueError):
        parse_concept_id(concept_id)


def test_concept_id_to_path_rejects_empty_concept_id(tmp_path):
    with pytest.raises(ValueError, match="at least one segment"):
        concept_id_to_path(tmp_path, ())


def test_concept_id_to_path_rejects_invalid_segment(tmp_path):
    with pytest.raises(ValueError, match="Invalid concept id segment"):
        concept_id_to_path(tmp_path, ("tables", "user name"))
