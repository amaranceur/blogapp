from rest_framework import status
from rest_framework.test import APITestCase

from .models import Post


class PostAPITests(APITestCase):
    def setUp(self):
        self.post = Post.objects.create(
            title="First post", content="Hello", author="Amar"
        )
        self.list_url = '/api/posts/'
        self.detail_url = f'/api/posts/{self.post.pk}/'

    def test_list(self):
        r = self.client.get(self.list_url)
        self.assertEqual(r.status_code, status.HTTP_200_OK)
        self.assertEqual(len(r.data), 1)

    def test_create(self):
        data = {"title": "Second post", "content": "World", "author": "Amar"}
        r = self.client.post(self.list_url, data, format='json')
        self.assertEqual(r.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Post.objects.count(), 2)

    def test_create_invalid_title(self):
        data = {"title": "Hi", "content": "World", "author": "Amar"}
        r = self.client.post(self.list_url, data, format='json')
        self.assertEqual(r.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('title', r.data)

    def test_retrieve(self):
        r = self.client.get(self.detail_url)
        self.assertEqual(r.status_code, status.HTTP_200_OK)
        self.assertEqual(r.data['title'], "First post")

    def test_retrieve_not_found(self):
        r = self.client.get('/api/posts/9999/')
        self.assertEqual(r.status_code, status.HTTP_404_NOT_FOUND)

    def test_put_requires_all_fields(self):
        r = self.client.put(self.detail_url, {"title": "Edited title"}, format='json')
        self.assertEqual(r.status_code, status.HTTP_400_BAD_REQUEST)

    def test_put_full_update(self):
        data = {"title": "Edited title", "content": "New", "author": "Amar"}
        r = self.client.put(self.detail_url, data, format='json')
        self.assertEqual(r.status_code, status.HTTP_200_OK)
        self.assertEqual(r.data['title'], "Edited title")

    def test_patch_partial_update(self):
        r = self.client.patch(self.detail_url, {"title": "Only title"}, format='json')
        self.assertEqual(r.status_code, status.HTTP_200_OK)
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "Only title")
        self.assertEqual(self.post.content, "Hello")

    def test_delete(self):
        r = self.client.delete(self.detail_url)
        self.assertEqual(r.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Post.objects.count(), 0)
