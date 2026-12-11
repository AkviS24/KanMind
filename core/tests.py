from unittest.mock import patch

from django.db import OperationalError
from django.test import TestCase, override_settings


class HealthCheckTests(TestCase):
    """Verify readiness, database failure handling and HTTP method limits."""

    def test_healthcheck_returns_ok_when_database_is_available(self):
        """Return HTTP 200 after a successful database query."""
        response = self.client.get("/health/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})

    @patch("core.health.connections")
    def test_healthcheck_returns_503_when_database_is_unavailable(
        self, mock_connections
    ):
        """Hide database exception details and return HTTP 503."""
        mock_connections.__getitem__.return_value.cursor.side_effect = (
            OperationalError("sensitive database detail")
        )

        response = self.client.get("/health/")

        self.assertEqual(response.status_code, 503)
        self.assertEqual(response.json(), {"status": "unavailable"})
        self.assertNotContains(
            response, "sensitive database detail", status_code=503
        )

    def test_healthcheck_rejects_non_get_requests(self):
        """Allow only GET requests to the readiness endpoint."""
        response = self.client.post("/health/")

        self.assertEqual(response.status_code, 405)

    @override_settings(
        SECURE_SSL_REDIRECT=True,
        SECURE_PROXY_SSL_HEADER=None,
        SECURE_REDIRECT_EXEMPT=[r"^health/$"],
    )
    def test_only_health_path_is_exempt_from_https_redirect(self):
        """Keep the internal health path reachable while redirecting other paths."""
        health_response = self.client.get("/health/")
        other_response = self.client.get("/health/extra/")

        self.assertEqual(health_response.status_code, 200)
        self.assertEqual(other_response.status_code, 301)


@override_settings(SECURE_SSL_REDIRECT=False)
class FrontendServingTests(TestCase):
    """Verify safe delivery of frontend and collected static files."""

    def setUp(self):
        """Create isolated frontend and static roots for each test."""
        import tempfile
        from pathlib import Path

        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        base = Path(self.temp_dir.name)
        self.frontend_root = base / "frontend"
        self.static_root = base / "staticfiles"
        (self.frontend_root / "pages" / "auth").mkdir(parents=True)
        (self.frontend_root / "shared" / "css").mkdir(parents=True)
        (self.static_root / "admin" / "css").mkdir(parents=True)
        (self.frontend_root / "index.html").write_text(
            "<h1>KanMind</h1>", encoding="utf-8"
        )
        (self.frontend_root / "pages" / "auth" / "login.html").write_text(
            "<h1>Login</h1>", encoding="utf-8"
        )
        (self.frontend_root / "shared" / "css" / "style.css").write_text(
            "body { display: block; }", encoding="utf-8"
        )
        (self.static_root / "admin" / "css" / "base.css").write_text(
            "body { color: black; }", encoding="utf-8"
        )
        self.settings_override = override_settings(
            FRONTEND_ROOT=self.frontend_root,
            STATIC_ROOT=self.static_root,
        )
        self.settings_override.enable()
        self.addCleanup(self.settings_override.disable)

    def test_frontend_root_serves_index(self):
        """Serve the frontend entry point at the container root."""
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "KanMind")

    def test_frontend_serves_nested_html_page(self):
        """Serve existing nested frontend pages."""
        response = self.client.get("/pages/auth/login.html")

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Login")

    def test_frontend_serves_assets_with_content_type(self):
        """Serve frontend assets with their detected MIME type."""
        response = self.client.get("/shared/css/style.css")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "text/css")

    def test_static_route_serves_collected_django_files(self):
        """Serve collected Django static files under the configured public prefix."""
        response = self.client.get(
            "/kanmind-demo-api/static/admin/css/base.css"
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "text/css")

    def test_missing_frontend_file_returns_404(self):
        """Return 404 instead of exposing directory contents or a fallback."""
        response = self.client.get("/does-not-exist.js")

        self.assertEqual(response.status_code, 404)

    def test_unknown_api_route_returns_404(self):
        """Do not route unknown API paths to the frontend file handler."""
        response = self.client.get("/api/not-existing/")

        self.assertEqual(response.status_code, 404)

    def test_hidden_frontend_file_returns_404(self):
        """Do not serve hidden files from the frontend directory."""
        (self.frontend_root / ".env").write_text("not public", encoding="utf-8")

        response = self.client.get("/.env")

        self.assertEqual(response.status_code, 404)

    def test_frontend_rejects_path_traversal(self):
        """Reject paths that attempt to leave the configured frontend root."""
        from django.http import Http404
        from django.test import RequestFactory

        from core.frontend import frontend_file

        request = RequestFactory().get("/")

        with self.assertRaises(Http404):
            frontend_file(request, "../manage.py")

    def test_frontend_rejects_post_requests(self):
        """Allow safe GET/HEAD requests only."""
        response = self.client.post("/")

        self.assertEqual(response.status_code, 405)
