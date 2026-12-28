import importlib.util
from pathlib import Path

import pytest


SCRIPT_PATH = Path(__file__).parents[1] / "scripts" / "check_release_version.py"
SPEC = importlib.util.spec_from_file_location("health_manager_release_version", SCRIPT_PATH)
RELEASE_VERSION = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(RELEASE_VERSION)


def test_release_tag_must_exactly_match_manifest_version():
    assert RELEASE_VERSION.validate_release_version("0.1.0-beta.19", "0.1.0-beta.19") == "0.1.0-beta.19"


def test_release_tag_rejects_leading_v_when_manifest_does_not_have_it():
    with pytest.raises(ValueError, match="does not match"):
        RELEASE_VERSION.validate_release_version("v0.1.0-beta.19", "0.1.0-beta.19")


def test_release_tag_rejects_manifest_version_mismatch():
    with pytest.raises(ValueError, match="does not match"):
        RELEASE_VERSION.validate_release_version("0.1.0-beta.19", "0.1.0-beta.18")


@pytest.mark.parametrize("release_tag", [None, "", "   "])
def test_release_tag_must_not_be_empty(release_tag):
    with pytest.raises(ValueError, match="Release tag is missing"):
        RELEASE_VERSION.validate_release_version(release_tag, "0.1.0-beta.19")


@pytest.mark.parametrize("manifest_version", [None, "", "   "])
def test_manifest_version_must_not_be_empty(manifest_version):
    with pytest.raises(ValueError, match="manifest is missing"):
        RELEASE_VERSION.validate_release_version("0.1.0-beta.19", manifest_version)
