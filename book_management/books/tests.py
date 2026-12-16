from django.template.loader import render_to_string
from django.test import SimpleTestCase


class BookTemplateTests(SimpleTestCase):
    def test_book_templates_render(self):
        for template_name in (
            "book_list.html",
            "book_form.html",
            "book_confirm_delete.html",
        ):
            with self.subTest(template_name=template_name):
                render_to_string(template_name, {"books": [], "form": ""})

    def test_book_list_links_to_add_view(self):
        rendered = render_to_string("book_list.html", {"books": []})

        self.assertIn('href="/books/add/"', rendered)
