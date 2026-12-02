
from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model

from skills.models import Skill
from .models import LearningGoal, Milestone


User = get_user_model()


class LearningGoalTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='student1',
            password='testpassword123',
            role='student'
        )

        self.other_user = User.objects.create_user(
            username='student2',
            password='testpassword123',
            role='student'
        )

        self.skill = Skill.objects.create(
            user=self.user,
            name='Python Programming'
        )

        self.other_skill = Skill.objects.create(
            user=self.other_user,
            name='Java Programming'
        )

        self.goal = LearningGoal.objects.create(
            user=self.user,
            skill=self.skill,
            title='Learn Django'
        )

        self.milestone = Milestone.objects.create(
            goal=self.goal,
            title='Complete Django basics'
        )

    def test_goal_list_requires_login(self):
        response = self.client.get(reverse('goal_list'))

        self.assertEqual(response.status_code, 302)

    def test_student_can_view_own_goals(self):
        self.client.force_login(self.user)

        response = self.client.get(reverse('goal_list'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Learn Django')

    def test_student_cannot_view_another_users_goal(self):
        self.client.force_login(self.other_user)

        response = self.client.get(
            reverse('goal_update', args=[self.goal.pk])
        )

        self.assertEqual(response.status_code, 404)

    def test_student_can_create_goal(self):
        self.client.force_login(self.user)

        response = self.client.post(
            reverse('goal_create'),
            {
                'skill': self.skill.pk,
                'title': 'Learn React',
                'description': 'Study React fundamentals',
                'target_date': ''
            }
        )

        self.assertEqual(response.status_code, 302)
        self.assertTrue(
            LearningGoal.objects.filter(
                user=self.user,
                title='Learn React'
            ).exists()
        )

    def test_goal_rejects_empty_title(self):
        self.client.force_login(self.user)

        response = self.client.post(
            reverse('goal_create'),
            {
                'skill': self.skill.pk,
                'title': '',
                'description': '',
                'target_date': ''
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            LearningGoal.objects.filter(user=self.user).count(),
            1
        )

    def test_goal_rejects_another_users_skill(self):
        self.client.force_login(self.user)

        response = self.client.post(
            reverse('goal_create'),
            {
                'skill': self.other_skill.pk,
                'title': 'Invalid Goal',
                'description': '',
                'target_date': ''
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(
            LearningGoal.objects.filter(
                title='Invalid Goal'
            ).exists()
        )

    def test_student_can_create_milestone(self):
        self.client.force_login(self.user)

        response = self.client.post(
            reverse('milestone_create', args=[self.goal.pk]),
            {
                'title': 'Build a Django project',
                'description': 'Practice Django',
                'due_date': ''
            }
        )

        self.assertEqual(response.status_code, 302)
        self.assertTrue(
            Milestone.objects.filter(
                goal=self.goal,
                title='Build a Django project'
            ).exists()
        )

    def test_student_cannot_toggle_another_users_milestone(self):
        self.client.force_login(self.other_user)

        response = self.client.post(
            reverse('milestone_toggle', args=[self.milestone.pk])
        )

        self.assertEqual(response.status_code, 404)
        self.milestone.refresh_from_db()
        self.assertFalse(self.milestone.is_completed)

    def test_milestone_toggle_requires_post(self):
        self.client.force_login(self.user)

        response = self.client.get(
            reverse('milestone_toggle', args=[self.milestone.pk])
        )

        self.assertEqual(response.status_code, 405)

    def test_student_can_toggle_milestone(self):
        self.client.force_login(self.user)

        response = self.client.post(
            reverse('milestone_toggle', args=[self.milestone.pk])
        )

        self.assertEqual(response.status_code, 302)
        self.milestone.refresh_from_db()
        self.assertTrue(self.milestone.is_completed)

    def test_milestone_delete_requires_post(self):
        self.client.force_login(self.user)

        response = self.client.get(
            reverse('milestone_delete', args=[self.milestone.pk])
        )

        self.assertEqual(response.status_code, 405)
        self.assertTrue(
            Milestone.objects.filter(pk=self.milestone.pk).exists()
        )
