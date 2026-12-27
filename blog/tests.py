from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Author, Post


class AuthorPostsViewTests(TestCase):
    def setUp(self):
        self.author = Author.objects.create(name="Автор", bio="Біографія")
        self.other_author = Author.objects.create(name="Інший автор", bio="Біографія")
        self.author_post = Post.objects.create(
            title="Пост автора",
            author=self.author,
            content="Текст",
            published_date=timezone.now(),
        )
        Post.objects.create(
            title="Чужий пост",
            author=self.other_author,
            content="Текст",
            published_date=timezone.now(),
        )

    def test_displays_only_posts_by_requested_author(self):
        response = self.client.get(
            reverse('author_posts', args=[self.author.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(list(response.context['posts']), [self.author_post])
        self.assertContains(response, "Пост автора")
        self.assertNotContains(response, "Чужий пост")

    def test_returns_404_for_unknown_author(self):
        response = self.client.get(reverse('author_posts', args=[999]))

        self.assertEqual(response.status_code, 404)

    def test_post_list_renders_posts(self):
        response = self.client.get(reverse('blog/post_list'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Пост автора")

    def test_post_detail_renders_post(self):
        response = self.client.get(reverse('post_detail', args=[self.author_post.pk]))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Пост автора")
