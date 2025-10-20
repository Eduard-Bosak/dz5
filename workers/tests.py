from django.test import TestCase, Client
from http import HTTPStatus


class TestStaticRoutes(TestCase):
    def setUp(self) -> None:
        self.guest_client = Client()
    def test_static_page(self) -> None:
        pages: tuple = ('', '/list/')
        for page in pages:
            response = self.guest_client.get(page)
            error_name: str = f'Ошибка {page}'
            self.assertEqual(response.status_code, HTTPStatus.OK, error_name)

    def test_url_correct_template(self) -> None:
        templates_url: dict = {
            '' : 'HomeWork/index.html/',
            '/list/' : 'HomeWork/personal.html/',
        }
        for adress in templates_url.items():
            with self.subTest(adress=adress):
                response = self.guest_client.get(adress)
                error_name: str = f'Ошибка {adress} ожидал шаблон{templates_url}'
                self.assertTemplateUsed(response, templates_url, error_name)




