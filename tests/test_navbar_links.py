from pathlib import Path

from web import create_app


def test_home_template_uses_auth_route_helpers():
    template_path = Path(__file__).resolve().parents[1] / "web" / "templates" / "home.html"
    content = template_path.read_text(encoding="utf-8")

    assert "url_for('auth.login')" in content
    assert "url_for('auth.signup')" in content


def test_auth_pages_render_without_errors():
    app = create_app()
    client = app.test_client()

    login_response = client.get("/login")
    signup_response = client.get("/signup")

    assert login_response.status_code == 200
    assert signup_response.status_code == 200
