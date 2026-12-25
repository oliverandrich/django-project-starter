import re
from pathlib import Path

from django.conf import settings
from django.contrib.staticfiles import finders
from django.test import Client, TestCase, override_settings

VENDORED = ("vendor/htmx/htmx.min.js", "vendor/htmx/ext/hx-sse.min.js")


@override_settings(ROOT_URLCONF="tests.urls")
class HtmxTest(TestCase):
    def test_home_page_loads_the_vendored_scripts(self):
        response = self.client.get("/")
        # No defer: deferred, htmx can start in a timer before hx-sse registers.
        for path in VENDORED:
            self.assertContains(response, f'<script src="{settings.STATIC_URL}{path}"></script>')

    def test_vendored_files_are_static_files(self):
        for path in VENDORED:
            self.assertIsNotNone(finders.find(path), path)

    def test_vendored_version_is_htmx_4(self):
        version = (Path(settings.BASE_DIR) / "assets/vendor/htmx/VERSION").read_text().strip()
        self.assertTrue(version.startswith("4."), version)

    def test_the_page_names_an_icon(self):
        # Without one, browsers request /favicon.ico and log a 404 on every page.
        response = self.client.get("/")
        self.assertContains(response, f'<link rel="icon" href="{settings.STATIC_URL}favicon.svg"')
        self.assertIsNotNone(finders.find("favicon.svg"))

    def test_body_boosts_links_for_all_descendants(self):
        # htmx 4 passes attributes to descendants only with the :inherited suffix.
        self.assertContains(self.client.get("/"), 'hx-boost:inherited="true"')

    def test_csrf_header_follows_the_cookie(self):
        # A token fixed in the page goes stale when login() rotates it; the cookie does not.
        response = self.client.get("/")
        self.assertContains(response, f'<script src="{settings.STATIC_URL}js/csrf.js"></script>')

        path = finders.find("js/csrf.js")
        assert isinstance(path, str), "js/csrf.js is no static file"
        script = Path(path).read_text()
        self.assertIn("htmx:config:request", script)
        self.assertIn("csrftoken=", script)

    def test_fallback_csrf_token_passes_the_csrf_check(self):
        client = Client(enforce_csrf_checks=True)
        page = client.get("/").content.decode()

        # Django renders a masked CSRF token as 64 alphanumeric characters.
        token = re.search(r'"([A-Za-z0-9]{64})"', page)
        assert token is not None, "base.html renders no fallback CSRF token"

        # 405 comes from the view, so CsrfViewMiddleware let the request through.
        response = client.post("/", headers={"X-CSRFToken": token[1]})

        self.assertEqual(response.status_code, 405)
