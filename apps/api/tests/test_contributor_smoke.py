from pathlib import Path

from fastapi.testclient import TestClient

from app.core.config import Settings
from app.main import app


def _repo_root() -> Path:
    return Path(__file__).resolve().parents[3]


def test_open_source_community_files_present():
    root = _repo_root()
    for required in ("LICENSE", "NOTICE", "SECURITY.md", "CODE_OF_CONDUCT.md", "README.md", "CONTRIBUTING.md"):
        assert (root / required).is_file(), f"Missing OSS file: {required}"
    assert "Apache License" in (root / "LICENSE").read_text(encoding="utf-8")


def test_env_example_keys_match_settings_schema():
    root = _repo_root()
    valid_fields = set(Settings.model_fields.keys())
    ignored_frontend_or_voice = {"NEXT_PUBLIC_API_URL", "GROQ_API_KEY"}
    for env_path in (root / ".env.example", root / "apps" / "api" / ".env.example"):
        if not env_path.exists():
            continue
        for raw_line in env_path.read_text(encoding="utf-8").splitlines():
            line = raw_line.split("#", 1)[0].strip()
            if not line or "=" not in line:
                continue
            key = line.split("=", 1)[0].strip()
            if key in ignored_frontend_or_voice:
                continue
            assert key.lower() in valid_fields, f"{env_path.name} defines unknown setting {key}"


def test_health_and_openapi_contract():
    client = TestClient(app)
    health = client.get("/api/v1/health")
    assert health.status_code == 200
    assert health.json()["status"] == "ok"

    schema = client.get("/openapi.json")
    assert schema.status_code == 200
    payload = schema.json()
    assert payload["info"]["title"] == "TerraCase"
    assert "/api/v1/complaints" in payload["paths"]
