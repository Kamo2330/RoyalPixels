from django.test import SimpleTestCase
from django.urls import reverse


class PageSmokeTests(SimpleTestCase):
    """Basic route tests for Royal Pixels public pages."""

    pages = (
        ('home', 'Royal Pixels'),
        ('about', 'About'),
        ('portfolio', 'Portfolio'),
        ('services', 'Services'),
        ('bookings', 'Book'),
        ('testimonials', 'Testimonial'),
        ('blog_list', 'Blog'),
        ('contact', 'Contact'),
    )

    def test_named_pages_return_200_and_brand(self):
        for name, expected_text in self.pages:
            with self.subTest(page=name):
                response = self.client.get(reverse(name))
                self.assertEqual(response.status_code, 200)
                self.assertContains(response, 'Royal Pixels')
                self.assertContains(response, expected_text)

    def test_unknown_page_returns_404(self):
        response = self.client.get('/does-not-exist/')
        self.assertEqual(response.status_code, 404)
