from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework.authtoken.models import Token
from .models import MenuItem, Booking
import datetime


class MenuItemTest(TestCase):
    def setUp(self):
        self.item = MenuItem.objects.create(title="Bruschetta", price=8.50, inventory=10)

    def test_str(self):
        self.assertEqual(str(self.item), "Bruschetta : 8.5")

    def test_menu_api_requires_auth(self):
        client = APIClient()
        response = client.get('/api/menu/')
        self.assertEqual(response.status_code, 401)

    def test_menu_api_list(self):
        user = User.objects.create_user(username='tester', password='secret123')
        token = Token.objects.create(user=user)
        client = APIClient()
        client.credentials(HTTP_AUTHORIZATION='Token ' + token.key)
        response = client.get('/api/menu/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json()), 1)
        self.assertEqual(response.json()[0]['title'], 'Bruschetta')


class BookingTest(TestCase):
    def test_booking_api_create(self):
        user = User.objects.create_user(username='tester2', password='secret123')
        token = Token.objects.create(user=user)
        client = APIClient()
        client.credentials(HTTP_AUTHORIZATION='Token ' + token.key)
        response = client.post('/api/bookings/', {
            'name': 'Ahmed',
            'no_of_guests': 2,
            'booking_date': '2026-12-20T19:00:00Z',
        }, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Booking.objects.count(), 1)
