from django.test import TestCase
from .models import Team, User, Activity, Workout, Leaderboard
from django.urls import reverse

class BasicModelTests(TestCase):
    def setUp(self):
        self.marvel = Team.objects.create(name='MarvelTest')
        self.user = User.objects.create(name='Tester', email='tester@example.com', team=self.marvel)

    def test_user_creation(self):
        self.assertEqual(User.objects.count(), 1)
        self.assertEqual(User.objects.first().email, 'tester@example.com')

class APITests(TestCase):
    def setUp(self):
        self.marvel = Team.objects.create(name='MarvelAPI')
        self.user = User.objects.create(name='APIUser', email='apiuser@example.com', team=self.marvel)

    def test_users_api(self):
        resp = self.client.get('/users/')
        self.assertEqual(resp.status_code, 200)

    def test_teams_api(self):
        resp = self.client.get('/teams/')
        self.assertEqual(resp.status_code, 200)
