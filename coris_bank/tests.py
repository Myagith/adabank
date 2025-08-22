from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse
from banks.models import Bank


class AuthAndSmokeTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='tester', password='secret')

    def test_login_logout_and_dashboard(self):
        resp = self.client.get(reverse('dashboard_home'))
        self.assertEqual(resp.status_code, 302)
        self.assertIn('/auth/login/', resp.url)
        # login
        resp = self.client.post(reverse('login'), {'username': 'tester', 'password': 'secret'})
        self.assertEqual(resp.status_code, 302)
        self.assertEqual(resp.url, '/')
        # dashboard loads
        resp = self.client.get(reverse('dashboard_home'))
        self.assertEqual(resp.status_code, 200)
        # logout
        resp = self.client.post(reverse('logout'))
        self.assertEqual(resp.status_code, 302)
        self.assertIn('/auth/login/', resp.url)

    def test_bank_crud_pages(self):
        self.client.login(username='tester', password='secret')
        # list
        resp = self.client.get(reverse('banks_list'))
        self.assertEqual(resp.status_code, 200)
        # create
        resp = self.client.post(reverse('banks_create'), {
            'name': 'Coris Bank Intl',
            'email': 'contact@coris.example',
            'phone': '123',
            'country': 'BF',
            'city': 'Ouaga',
        })
        self.assertEqual(resp.status_code, 302)
        bank = Bank.objects.get(name='Coris Bank Intl')
        # update
        resp = self.client.post(reverse('banks_update', args=[bank.id]), {
            'name': 'Coris Bank Intl',
            'email': 'contact@coris.example',
            'phone': '456',
            'country': 'BF',
            'city': 'Ouaga',
        })
        self.assertEqual(resp.status_code, 302)
        # delete
        resp = self.client.post(reverse('banks_delete', args=[bank.id]))
        self.assertEqual(resp.status_code, 302)