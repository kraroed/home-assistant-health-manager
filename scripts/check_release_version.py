"""Validate that a pushed release tag matches the integration manifest version."""

import json
import os
from pathlib import Path


def validate_release_version(release_tag, manifest_version):
    """Raise ValueError unless a non-empty tag exactly matches the manifest version."""
    if not isinstance(manifest_version, str) or not manifest_version.strip():
        raise ValueError("Integration manifest is missing its version field.")
    if not isinstance(release_tag, str) or not release_tag.strip():
        raise ValueError("Release tag is missing.")
    if release_tag != manifest_version:
        raise ValueError(
            f"Release tag {release_tag!r} does not match manifest version "
            f"{manifest_version!r}."
        )
    return release_tag


def main():
    manifest_path = Path("custom_components/home_assistant_health_manager/manifest.json")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    version = validate_release_version(
        os.environ.get("RELEASE_TAG"),
        manifest.get("version"),
    )
    print(f"Release tag and manifest version both match: {version}")


if __name__ == "__main__":
    main()
