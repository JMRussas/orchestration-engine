"""Direct navigation must load React without hiding missing API/static routes."""

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from backend.frontend import FrontendFiles


@pytest.fixture
def client(tmp_path):
    (tmp_path / "index.html").write_text("<html>portfolio application</html>")
    (tmp_path / "assets").mkdir()
    (tmp_path / "assets" / "app.js").write_text("const loaded = true;")
    app = FastAPI()
    app.mount("/", FrontendFiles(directory=tmp_path, html=True))
    with TestClient(app) as client:
        yield client


@pytest.mark.parametrize("path", ["/", "/register", "/login", "/project/demo", "/project/demo/task/task1", "/auth/oidc/callback"])
def test_direct_client_navigation(client, path):
    response = client.get(path)
    assert response.status_code == 200
    assert "portfolio application" in response.text


@pytest.mark.parametrize("path", ["/api/missing", "/assets/missing.js", "/unknown"])
def test_missing_resources_remain_404(client, path):
    assert client.get(path).status_code == 404


def test_assets_are_served_unchanged(client):
    response = client.get("/assets/app.js")
    assert response.status_code == 200
    assert response.text == "const loaded = true;"


def test_post_does_not_receive_html_fallback(client):
    assert client.post("/register").status_code == 405
