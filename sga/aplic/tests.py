from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from PIL import Image
from io import BytesIO

from .models import Posts
from .forms import PostForm, ProfileForm


def make_image(name='teste.jpg', image_format='JPEG'):
    output = BytesIO()
    image = Image.new('RGB', (10, 10), color='blue')
    image.save(output, format=image_format)
    return SimpleUploadedFile(
        name,
        output.getvalue(),
        content_type=f'image/{image_format.lower()}',
    )


class AuthenticationProtectionTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='usuario', password='senha123')

    def test_anonymous_user_cannot_create_post(self):
        response = self.client.post(
            reverse('criar_post'),
            {'title': 'Titulo', 'description': 'Descricao'},
        )
        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response['Location'])

    def test_anonymous_user_cannot_comment(self):
        post = Posts.objects.create(
            title='Post',
            description='Descricao',
            user=self.user,
        )
        response = self.client.post(
            reverse('add_comment', args=[post.id]),
            {'content': 'Comentario'},
        )
        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response['Location'])

    def test_empty_comment_is_rejected(self):
        self.client.login(username='usuario', password='senha123')
        post = Posts.objects.create(
            title='Post',
            description='Descricao',
            user=self.user,
        )
        response = self.client.post(
            reverse('add_comment', args=[post.id]),
            {'content': '   '},
        )
        self.assertRedirects(
            response,
            reverse('post_detail', args=[post.id]),
            fetch_redirect_response=False,
        )
        self.assertFalse(post.comments.exists())


class UploadValidationTests(TestCase):
    def test_valid_post_image_is_accepted(self):
        form = PostForm(
            data={'title': 'Titulo', 'description': 'Descricao'},
            files={'image': make_image()},
        )
        self.assertTrue(form.is_valid(), form.errors)

    def test_html_disguised_as_image_is_rejected(self):
        upload = SimpleUploadedFile(
            'malicious.jpg',
            b'<html><body>not an image</body></html>',
            content_type='image/jpeg',
        )
        form = PostForm(
            data={'title': 'Titulo', 'description': 'Descricao'},
            files={'image': upload},
        )
        self.assertFalse(form.is_valid())
        self.assertIn('image', form.errors)

    def test_profile_rejects_file_over_five_mb(self):
        upload = SimpleUploadedFile(
            'grande.png',
            b'x' * (5 * 1024 * 1024 + 1),
            content_type='image/png',
        )
        form = ProfileForm(files={'avatar': upload})
        self.assertFalse(form.is_valid())
        self.assertIn('avatar', form.errors)


class ProfileAuthorizationTests(TestCase):
    def setUp(self):
        self.owner = User.objects.create_user(username='dono', password='senha123')
        self.other = User.objects.create_user(username='outro', password='senha123')

    def test_user_cannot_edit_another_profile(self):
        self.client.login(username='outro', password='senha123')
        response = self.client.post(
            reverse('edit_profile', args=[self.owner.username]),
            {'full_name': 'Nao permitido'},
        )
        self.assertRedirects(
            response,
            reverse('profile', args=[self.owner.username]),
            fetch_redirect_response=False,
        )
