from rest_framework.test import APIClient
from django.test import TestCase
from ninja_jwt.tokens import RefreshToken
from blog.models import Category, Article, Commentary
from users.models import User


class ArticleAPITestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123',
            first_name='Test',
            last_name='User'
        )
        self.other_user = User.objects.create_user(
            username='otheruser',
            password='otherpass123'
        )
        self.category = Category.objects.create(name='Test Category')
        self.article = Article.objects.create(
            title='Test Article',
            text='Test content',
            category=self.category,
            author=self.user
        )

        # Получаем токен для аутентификации
        refresh = RefreshToken.for_user(self.user)
        self.access_token = str(refresh.access_token)

        refresh_other = RefreshToken.for_user(self.other_user)
        self.other_access_token = str(refresh_other.access_token)

    def test_article_create_success(self):
        """Тест успешного создания статьи"""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.access_token}')
        data = {
            'title': 'New Article',
            'text': 'New content',
            'category': self.category.id
        }
        response = self.client.post('/api/blog/articles/', data, format='json')
        self.assertEqual(response.status_code, 201)
        response_data = response.json()
        self.assertEqual(response_data['title'], 'New Article')
        self.assertTrue(Article.objects.filter(title='New Article').exists())

    def test_article_create_unauthorized(self):
        """Тест создания статьи без авторизации"""
        data = {
            'title': 'New Article',
            'text': 'New content',
            'category': self.category.id
        }
        response = self.client.post('/api/blog/articles/', data, format='json')
        self.assertEqual(response.status_code, 401)

    def test_article_list(self):
        """Тест получения списка статей"""
        response = self.client.get('/api/blog/articles/')
        self.assertEqual(response.status_code, 200)
        response_data = response.json()
        self.assertEqual(len(response_data), 1)
        self.assertEqual(response_data[0]['title'], 'Test Article')

    def test_article_retrieve(self):
        """Тест получения конкретной статьи"""
        response = self.client.get(f'/api/blog/articles/{self.article.id}/')
        self.assertEqual(response.status_code, 200)
        response_data = response.json()
        self.assertEqual(response_data['title'], 'Test Article')

    def test_article_update_author(self):
        """Тест обновления статьи автором"""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.access_token}')
        data = {
            'title': 'Updated Title',
            'text': 'Updated content'
        }
        response = self.client.put(
            f'/api/blog/articles/{self.article.id}/',
            data,
            format='json'
        )
        self.assertEqual(response.status_code, 200)
        response_data = response.json()
        self.assertEqual(response_data['title'], 'Updated Title')
        self.article.refresh_from_db()
        self.assertEqual(self.article.title, 'Updated Title')

    def test_article_update_non_author(self):
        """Тест обновления статьи не автором"""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.other_access_token}')
        data = {'title': 'Unauthorized Update'}
        response = self.client.put(
            f'/api/blog/articles/{self.article.id}/',
            data,
            format='json'
        )
        self.assertEqual(response.status_code, 403)

    def test_article_delete_author(self):
        """Тест удаления статьи автором"""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.access_token}')
        response = self.client.delete(f'/api/blog/articles/{self.article.id}/')
        self.assertEqual(response.status_code, 200)
        response_data = response.json()
        self.assertEqual(response_data['result'], True)
        self.assertFalse(Article.objects.filter(id=self.article.id).exists())

    def test_article_delete_non_author(self):
        """Тест удаления статьи не автором"""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.other_access_token}')
        response = self.client.delete(f'/api/blog/articles/{self.article.id}/')
        self.assertEqual(response.status_code, 403)
        self.assertTrue(Article.objects.filter(id=self.article.id).exists())


class CommentaryAPITestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.other_user = User.objects.create_user(
            username='otheruser',
            password='otherpass123'
        )
        self.category = Category.objects.create(name='Test Category')
        self.article = Article.objects.create(
            title='Test Article',
            text='Test content',
            category=self.category,
            author=self.user
        )
        self.commentary = Commentary.objects.create(
            text='Test comment',
            article=self.article,
            author=self.user
        )

        refresh = RefreshToken.for_user(self.user)
        self.access_token = str(refresh.access_token)

        refresh_other = RefreshToken.for_user(self.other_user)
        self.other_access_token = str(refresh_other.access_token)

    def test_commentary_create_success(self):
        """Тест успешного создания комментария"""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.access_token}')
        data = {
            'text': 'New comment',
            'article': self.article.id
        }
        response = self.client.post('/api/blog/commentaries/', data, format='json')
        self.assertEqual(response.status_code, 201)
        response_data = response.json()
        self.assertEqual(response_data['text'], 'New comment')
        self.assertTrue(Commentary.objects.filter(text='New comment').exists())

    def test_commentary_create_unauthorized(self):
        """Тест создания комментария без авторизации"""
        data = {
            'text': 'New comment',
            'article': self.article.id
        }
        response = self.client.post('/api/blog/commentaries/', data, format='json')
        self.assertEqual(response.status_code, 401)

    def test_commentary_list(self):
        """Тест получения списка комментариев"""
        response = self.client.get('/api/blog/commentaries/')
        self.assertEqual(response.status_code, 200)
        response_data = response.json()
        self.assertEqual(len(response_data), 1)
        self.assertEqual(response_data[0]['text'], 'Test comment')

    def test_commentary_retrieve(self):
        """Тест получения конкретного комментария"""
        response = self.client.get(f'/api/blog/commentaries/{self.commentary.id}/')
        self.assertEqual(response.status_code, 200)
        response_data = response.json()
        self.assertEqual(response_data['text'], 'Test comment')

    def test_commentary_update_author(self):
        """Тест обновления комментария автором"""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.access_token}')
        data = {'text': 'Updated comment'}
        response = self.client.put(
            f'/api/blog/commentaries/{self.commentary.id}/',
            data,
            format='json'
        )
        self.assertEqual(response.status_code, 200)
        response_data = response.json()  # Используем .json()
        self.assertEqual(response_data['text'], 'Updated comment')
        self.commentary.refresh_from_db()
        self.assertEqual(self.commentary.text, 'Updated comment')

    def test_commentary_update_non_author(self):
        """Тест обновления комментария не автором"""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.other_access_token}')
        data = {'text': 'Unauthorized update'}
        response = self.client.put(
            f'/api/blog/commentaries/{self.commentary.id}/',
            data,
            format='json'
        )
        self.assertEqual(response.status_code, 403)

    def test_commentary_delete_author(self):
        """Тест удаления комментария автором"""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.access_token}')
        response = self.client.delete(f'/api/blog/commentaries/{self.commentary.id}/')
        self.assertEqual(response.status_code, 200)
        response_data = response.json()  # Используем .json()
        self.assertEqual(response_data['result'], True)
        self.assertFalse(Commentary.objects.filter(id=self.commentary.id).exists())

    def test_commentary_delete_non_author(self):
        """Тест удаления комментария не автором"""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.other_access_token}')
        response = self.client.delete(f'/api/blog/commentaries/{self.commentary.id}/')
        self.assertEqual(response.status_code, 403)
        self.assertTrue(Commentary.objects.filter(id=self.commentary.id).exists())


class ArticleWithCommentsTestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='testpass123')
        self.category = Category.objects.create(name='Test Category')
        self.article = Article.objects.create(
            title='Test Article',
            text='Test content',
            category=self.category,
            author=self.user
        )
        self.comment1 = Commentary.objects.create(
            text='First comment',
            article=self.article,
            author=self.user
        )
        self.comment2 = Commentary.objects.create(
            text='Second comment',
            article=self.article,
            author=self.user
        )

    def test_article_with_comments(self):
        """Тест получения статьи с комментариями"""
        response = self.client.get(f'/api/blog/articles/{self.article.id}/')
        self.assertEqual(response.status_code, 200)
        response_data = response.json()
        self.assertEqual(response_data['title'], 'Test Article')
        self.assertIn('commentaries', response_data)
        self.assertEqual(len(response_data['commentaries']), 2)
