from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse
from apps.users.models import UserProfile


class UserModelTestCase(TestCase):
    """Test cases for User and UserProfile models"""

    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123',
            first_name='Test',
            last_name='User'
        )

    def test_user_creation(self):
        """Test that user is created successfully"""
        self.assertEqual(self.user.username, 'testuser')
        self.assertEqual(self.user.email, 'test@example.com')
        self.assertTrue(self.user.check_password('testpass123'))

    def test_user_profile_auto_created(self):
        """Test that UserProfile is automatically created via signal"""
        self.assertTrue(hasattr(self.user, 'profile'))
        self.assertIsInstance(self.user.profile, UserProfile)

    def test_user_profile_str(self):
        """Test UserProfile string representation"""
        self.assertEqual(str(self.user.profile), 'Perfil de testuser')

    def test_user_profile_fields(self):
        """Test UserProfile fields can be updated"""
        self.user.profile.phone = '+1-555-1234'
        self.user.profile.address = '123 Test Street'
        self.user.profile.bio = 'Test bio'
        self.user.profile.save()
        
        profile = UserProfile.objects.get(user=self.user)
        self.assertEqual(profile.phone, '+1-555-1234')
        self.assertEqual(profile.address, '123 Test Street')
        self.assertEqual(profile.bio, 'Test bio')


class UserViewsTestCase(TestCase):
    """Test cases for user management views"""

    def setUp(self):
        self.client = Client()
        
        # Create superuser for testing admin functions
        self.admin = User.objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='admin123'
        )
        
        # Create regular user
        self.regular_user = User.objects.create_user(
            username='regular',
            email='regular@example.com',
            password='regular123'
        )

    def test_user_list_requires_login(self):
        """Test that user list requires authentication"""
        response = self.client.get(reverse('users:list'))
        self.assertEqual(response.status_code, 302)  # Redirect to login

    def test_user_list_requires_superuser(self):
        """Test that user list requires superuser privileges"""
        self.client.login(username='regular', password='regular123')
        response = self.client.get(reverse('users:list'))
        self.assertEqual(response.status_code, 302)  # Redirect to dashboard

    def test_user_list_accessible_by_superuser(self):
        """Test that superuser can access user list"""
        self.client.login(username='admin', password='admin123')
        response = self.client.get(reverse('users:list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Gestión de Usuarios')

    def test_user_create_view(self):
        """Test user creation view"""
        self.client.login(username='admin', password='admin123')
        response = self.client.get(reverse('users:create'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Crear Nuevo Usuario')

    def test_user_create_post(self):
        """Test creating a new user via POST"""
        self.client.login(username='admin', password='admin123')
        
        user_data = {
            'username': 'newuser',
            'email': 'newuser@example.com',
            'first_name': 'New',
            'last_name': 'User',
            'password1': 'testpass123!',
            'password2': 'testpass123!',
        }
        
        response = self.client.post(reverse('users:create'), user_data)
        self.assertEqual(response.status_code, 302)  # Redirect after success
        
        # Verify user was created
        new_user = User.objects.get(username='newuser')
        self.assertEqual(new_user.email, 'newuser@example.com')
        self.assertEqual(new_user.first_name, 'New')

    def test_user_detail_view(self):
        """Test user detail view"""
        self.client.login(username='admin', password='admin123')
        response = self.client.get(reverse('users:detail', kwargs={'pk': self.regular_user.pk}))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.regular_user.username)
        self.assertContains(response, self.regular_user.email)

    def test_user_update_view(self):
        """Test user update view"""
        self.client.login(username='admin', password='admin123')
        response = self.client.get(reverse('users:edit', kwargs={'pk': self.regular_user.pk}))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Editar Usuario')

    def test_user_update_post(self):
        """Test updating user via POST"""
        self.client.login(username='admin', password='admin123')
        
        update_data = {
            'username': 'regular',
            'email': 'updated@example.com',
            'first_name': 'Updated',
            'last_name': 'Name',
            'is_active': True,
            'is_staff': False,
            'is_superuser': False,
            'phone': '+1-555-9999',
            'address': '456 Updated St',
            'bio': 'Updated bio',
        }
        
        response = self.client.post(
            reverse('users:edit', kwargs={'pk': self.regular_user.pk}),
            update_data
        )
        
        # Refresh from database
        self.regular_user.refresh_from_db()
        self.assertEqual(self.regular_user.email, 'updated@example.com')
        self.assertEqual(self.regular_user.first_name, 'Updated')

    def test_user_delete_view(self):
        """Test user delete confirmation view"""
        self.client.login(username='admin', password='admin123')
        response = self.client.get(reverse('users:delete', kwargs={'pk': self.regular_user.pk}))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Confirmar Eliminación')

    def test_user_delete_post(self):
        """Test deleting user via POST"""
        self.client.login(username='admin', password='admin123')
        
        user_to_delete = User.objects.create_user(
            username='todelete',
            email='delete@example.com',
            password='pass123'
        )
        
        response = self.client.post(
            reverse('users:delete', kwargs={'pk': user_to_delete.pk})
        )
        
        self.assertEqual(response.status_code, 302)  # Redirect after deletion
        
        # Verify user was deleted
        with self.assertRaises(User.DoesNotExist):
            User.objects.get(username='todelete')

    def test_user_search_functionality(self):
        """Test user search in list view"""
        self.client.login(username='admin', password='admin123')
        
        # Create test users
        User.objects.create_user(username='searchtest', email='search@test.com', password='pass123')
        
        response = self.client.get(reverse('users:list'), {'q': 'searchtest'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'searchtest')


class AuthenticationTestCase(TestCase):
    """Test cases for authentication system"""

    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_login_view_accessible(self):
        """Test that login view is accessible"""
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Iniciar Sesión')

    def test_login_success(self):
        """Test successful login"""
        response = self.client.post(reverse('login'), {
            'username': 'testuser',
            'password': 'testpass123',
        })
        self.assertEqual(response.status_code, 302)  # Redirect after login

    def test_login_failure(self):
        """Test failed login with wrong password"""
        response = self.client.post(reverse('login'), {
            'username': 'testuser',
            'password': 'wrongpassword',
        })
        self.assertEqual(response.status_code, 200)  # Stay on login page
        self.assertContains(response, 'Usuario o contraseña incorrectos')

    def test_logout(self):
        """Test logout functionality"""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('logout'))
        self.assertEqual(response.status_code, 302)  # Redirect after logout

    def test_dashboard_requires_login(self):
        """Test that dashboard requires authentication"""
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 302)  # Redirect to login

    def test_dashboard_accessible_when_logged_in(self):
        """Test that authenticated users can access dashboard"""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Dashboard')


class DashboardTestCase(TestCase):
    """Test cases for dashboard functionality"""

    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.client.login(username='testuser', password='testpass123')

    def test_dashboard_displays_statistics(self):
        """Test that dashboard displays user statistics"""
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Total Usuarios')
        self.assertContains(response, 'Usuarios Activos')
        self.assertContains(response, 'Administradores')

    def test_dashboard_chart_data(self):
        """Test that dashboard provides chart data"""
        response = self.client.get(reverse('dashboard'))
        self.assertIn('months_data', response.context)
        self.assertIn('users_per_month', response.context)
        self.assertIn('latest_users', response.context)
