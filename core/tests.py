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
