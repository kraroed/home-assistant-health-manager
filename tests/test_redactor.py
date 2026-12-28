from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

MODULE_PATH = (
    Path(__file__).parents[1]
    / "custom_components"
    / "home_assistant_health_manager"
    / "redactor.py"
)
SPEC = spec_from_file_location("health_manager_redactor", MODULE_PATH)
REDACTOR = module_from_spec(SPEC)
SPEC.loader.exec_module(REDACTOR)


def test_redact_text_removes_common_secret_and_identifier_patterns():
    source = (
        "Authorization: Bearer abcdefgh123456 "
        "password=hunter2 token=token-value-123 "
        "email=alice@example.com mac=AA:BB:CC:DD:EE:FF "
        "ip=192.0.2.10 "
        "url=https://private:secret@example.com/path "
        "uuid=123e4567-e89b-12d3-a456-426614174000 "
        "entity=sensor.private_entity "
        "home=/home/alice/config/secrets.yaml "
        "windows=C:\\Users\\Alice\\config\\secrets.yaml "
        "key=ABCDEF0123456789ABCDEF0123456789 "
        "location=43.6150,-116.2023"
    )

    cleaned, counts = REDACTOR.redact_text(source)

    for secret in (
        "abcdefgh123456", "hunter2", "token-value-123",
        "alice@example.com", "AA:BB:CC:DD:EE:FF", "192.0.2.10",
        "private:secret", "123e4567-e89b-12d3-a456-426614174000",
        "sensor.private_entity", "/home/alice", "C:\\Users\\Alice",
        "ABCDEF0123456789ABCDEF0123456789", "43.6150,-116.2023",
    ):
        assert secret not in cleaned

    assert counts["bearer_token"] == 1
    assert counts["assignment_secret"] >= 2
    assert counts["email"] == 1
    assert counts["mac_address"] == 1
    assert counts["ipv4"] == 1
    assert counts["url_credentials"] == 1
    assert counts["uuid"] == 1
    assert counts["entity_id"] == 1
    assert counts["home_path"] == 1
    assert counts["windows_user_path"] == 1
    assert counts["long_token"] == 1
    assert counts["coordinates"] == 1


def test_redact_object_walks_nested_lists_and_mapping_values():
    source = {
        "summary": "Contact alice@example.com",
        "nested": [
            {"detail": "Authorization: Bearer abcdefgh123456"},
            ["sensor.private_entity", "password=hunter2"],
        ],
    }

    cleaned, counts = REDACTOR.redact_object(source)

    rendered = str(cleaned)
    assert "alice@example.com" not in rendered
    assert "abcdefgh123456" not in rendered
    assert "sensor.private_entity" not in rendered
    assert "hunter2" not in rendered
    assert counts["email"] == 1
    assert counts["bearer_token"] == 1
    assert counts["entity_id"] == 1
    assert counts["assignment_secret"] == 1
