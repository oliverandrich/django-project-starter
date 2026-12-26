from django.template import Context, Template
from django.test import SimpleTestCase


class TemplateBuiltinsTest(SimpleTestCase):
    def test_a_template_shows_an_icon_without_load(self):
        html = Template('{% lucide "house" size=20 class="icon" %}').render(Context())

        self.assertTrue(html.startswith("<svg "), html)
        self.assertIn('width="20"', html)
        self.assertIn('class="icon"', html)
