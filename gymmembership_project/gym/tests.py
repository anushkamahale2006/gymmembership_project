from django.test import TestCase
from django.urls import reverse
from .models import gym
# Create your tests here.

class GymModelTest(TestCase):
    def setUp(self):
        self.gym = gym.objects.create(name='Test Gym', location='Test Location', membership_fee=50.00)

    def test_gym_creation(self):
        self.assertEqual(self.gym.name, 'Test Gym')
        self.assertEqual(self.gym.location, 'Test Location')
        self.assertEqual(self.gym.membership_fee, 50.00)

    def test_gym_list_renders_editable_text_fields(self):
        response = self.client.get(reverse('gym_list'))
        self.assertEqual(response.status_code, 200)
        for field in ['name', 'location', 'membership_fee']:
            self.assertContains(response, f'data-field="{field}"')