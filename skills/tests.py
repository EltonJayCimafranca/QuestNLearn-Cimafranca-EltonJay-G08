from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from .models import Skill

User = get_user_model()


class SkillFeatureTests(TestCase):

    def setUp(self):
        self.student = User.objects.create_user(
            username='student1',
            email='student1@example.com',
            password='SecurePass123!',
            role='student'
        )

        self.other_student = User.objects.create_user(
            username='student2',
            email='student2@example.com',
            password='SecurePass123!',
            role='student'
        )

        self.skill = Skill.objects.create(
            user=self.student,
            name='Python',
            description='Learn Python programming'
        )

        self.other_skill = Skill.objects.create(
            user=self.other_student,
            name='Java',
            description='Learn Java programming'
        )

    def test_skill_list_requires_login(self):
        response = self.client.get(reverse('skill_list'))
        self.assertRedirects(
            response,
            f"{reverse('login')}?next={reverse('skill_list')}"
        )

    def test_student_can_view_own_skills(self):
        self.client.login(
            username='student1',
            password='SecurePass123!'
        )

        response = self.client.get(reverse('skill_list'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Python')
        self.assertNotContains(response, 'Java')

    def test_student_can_create_skill(self):
        self.client.login(
            username='student1',
            password='SecurePass123!'
        )

        response = self.client.post(reverse('skill_create'), {
            'name': 'Django',
            'description': 'Learn Django framework',
            'category': '',
        })

        self.assertRedirects(response, reverse('skill_list'))
        self.assertTrue(
            Skill.objects.filter(
                user=self.student,
                name='Django'
            ).exists()
        )

    def test_duplicate_skill_name_is_rejected(self):
        self.client.login(
            username='student1',
            password='SecurePass123!'
        )

        response = self.client.post(reverse('skill_create'), {
            'name': 'python',
            'description': 'Duplicate skill',
            'category': '',
        })

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            Skill.objects.filter(user=self.student).count(),
            1
        )

    def test_empty_skill_name_is_rejected(self):
        self.client.login(
            username='student1',
            password='SecurePass123!'
        )

        response = self.client.post(reverse('skill_create'), {
            'name': '   ',
            'description': 'Invalid skill',
            'category': '',
        })

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            Skill.objects.filter(user=self.student).count(),
            1
        )

    def test_student_cannot_edit_another_users_skill(self):
        self.client.login(
            username='student1',
            password='SecurePass123!'
        )

        response = self.client.get(
            reverse('skill_update', args=[self.other_skill.pk])
        )

        self.assertEqual(response.status_code, 404)

    def test_student_cannot_delete_another_users_skill(self):
        self.client.login(
            username='student1',
            password='SecurePass123!'
        )

        response = self.client.post(
            reverse('skill_delete', args=[self.other_skill.pk])
        )

        self.assertEqual(response.status_code, 404)
        self.assertTrue(
            Skill.objects.filter(pk=self.other_skill.pk).exists()
        )

    def test_skill_delete_get_shows_confirmation_without_deleting(self):
        self.client.login(
            username='student1',
            password='SecurePass123!'
        )

        response = self.client.get(
            reverse('skill_delete', args=[self.skill.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertTrue(
            Skill.objects.filter(pk=self.skill.pk).exists()
        )

    def test_student_can_delete_own_skill_with_post(self):
        self.client.login(
            username='student1',
            password='SecurePass123!'
        )

        response = self.client.post(
            reverse('skill_delete', args=[self.skill.pk])
        )

        self.assertRedirects(response, reverse('skill_list'))
        self.assertFalse(
            Skill.objects.filter(pk=self.skill.pk).exists()
        )
