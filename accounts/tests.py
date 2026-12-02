from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model

User = get_user_model()


class AccountFeatureTests(TestCase):

    def setUp(self):
        self.student = User.objects.create_user(
            username='student1',
            email='student1@example.com',
            password='SecurePass123!',
            role='student'
        )

        self.admin = User.objects.create_user(
            username='admin1',
            email='admin1@example.com',
            password='SecurePass123!',
            role='admin'
        )

    def test_registration_page_loads(self):
        response = self.client.get(reverse('register'))
        self.assertEqual(response.status_code, 200)

    def test_student_can_register(self):
        response = self.client.post(reverse('register'), {
            'first_name': 'Test',
            'last_name': 'Student',
            'username': 'newstudent',
            'email': 'newstudent@example.com',
            'password1': 'N0tSimilar!Pass2026',
            'password2': 'N0tSimilar!Pass2026',
        })

        self.assertRedirects(response, reverse('login'))

        user = User.objects.get(username='newstudent')
        self.assertEqual(user.role, 'student')

    def test_registration_rejects_duplicate_email(self):
        response = self.client.post(reverse('register'), {
            'first_name': 'Another',
            'last_name': 'Student',
            'username': 'anotherstudent',
            'email': 'STUDENT1@example.com',
            'password1': 'N0tSimilar!Pass2026',
            'password2': 'N0tSimilar!Pass2026',
        })

        self.assertEqual(response.status_code, 200)
        self.assertFalse(
            User.objects.filter(username='anotherstudent').exists()
        )

    def test_student_login_redirects_to_student_dashboard(self):
        response = self.client.post(reverse('login'), {
            'username': 'student1',
            'password': 'SecurePass123!',
        })

        self.assertRedirects(response, '/dashboard/student/')

    def test_admin_login_redirects_to_admin_dashboard(self):
        response = self.client.post(reverse('login'), {
            'username': 'admin1',
            'password': 'SecurePass123!',
        })

        self.assertRedirects(response, '/dashboard/admin/')

    def test_profile_requires_login(self):
        response = self.client.get(reverse('profile'))

        self.assertRedirects(
            response,
            f"{reverse('login')}?next={reverse('profile')}"
        )

    def test_authenticated_student_can_view_profile(self):
        self.client.login(
            username='student1',
            password='SecurePass123!'
        )

        response = self.client.get(reverse('profile'))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.context['form'].instance,
            self.student
        )

    def test_student_can_update_profile(self):
        self.client.login(
            username='student1',
            password='SecurePass123!'
        )

        response = self.client.post(reverse('profile'), {
            'first_name': 'Updated',
            'last_name': 'Student',
            'email': 'updated@example.com',
            'contact_number': '09123456789',
        })

        self.assertRedirects(response, reverse('profile'))

        self.student.refresh_from_db()
        self.assertEqual(self.student.first_name, 'Updated')
        self.assertEqual(self.student.email, 'updated@example.com')

    def test_profile_rejects_another_users_email(self):
        self.client.login(
            username='student1',
            password='SecurePass123!'
        )

        response = self.client.post(reverse('profile'), {
            'first_name': 'Test',
            'last_name': 'Student',
            'email': 'admin1@example.com',
            'contact_number': '09123456789',
        })

        self.assertEqual(response.status_code, 200)

        self.student.refresh_from_db()
        self.assertEqual(
            self.student.email,
            'student1@example.com'
        )
