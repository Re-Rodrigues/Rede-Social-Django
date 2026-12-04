from io import BytesIO
import uuid

from django import forms
from django.core.files.base import ContentFile
from PIL import Image, UnidentifiedImageError
from .models import Posts, Profile
from django.contrib.auth.models import User

MAX_IMAGE_SIZE = 5 * 1024 * 1024
ALLOWED_IMAGE_FORMATS = {'JPEG', 'PNG', 'WEBP'}


def validate_and_reencode_image(upload):
    if not upload:
        return upload
    if upload.size > MAX_IMAGE_SIZE:
        raise forms.ValidationError("A imagem deve ter no máximo 5 MB.")

    try:
        upload.seek(0)
        with Image.open(upload) as image:
            image_format = image.format
            if image_format not in ALLOWED_IMAGE_FORMATS:
                raise forms.ValidationError("Aceitamos apenas imagens JPEG, PNG ou WebP.")
            image.verify()

        upload.seek(0)
        with Image.open(upload) as image:
            image.load()
            output = BytesIO()
            save_format = image_format
            save_kwargs = {}
            if save_format == 'JPEG':
                if image.mode not in ('RGB', 'L'):
                    image = image.convert('RGB')
                save_kwargs['quality'] = 85
                extension = 'jpg'
            elif save_format == 'PNG':
                extension = 'png'
            else:
                save_format = 'WEBP'
                save_kwargs['quality'] = 85
                extension = 'webp'
            image.save(output, format=save_format, **save_kwargs)
    except (UnidentifiedImageError, OSError, ValueError):
        raise forms.ValidationError("Arquivo de imagem inválido.")

    output.seek(0)
    filename = f'{uuid.uuid4().hex}.{extension}'
    return ContentFile(output.read(), name=filename)

class PostForm(forms.ModelForm):
    class Meta:
        model = Posts
        fields = ['title', 'description', 'image']

    def clean_image(self):
        return validate_and_reencode_image(self.cleaned_data.get('image'))


class UserRegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput())
    password_confirm = forms.CharField(widget=forms.PasswordInput())

    class Meta:
        model = User
        fields = ['username']

    def clean_password_confirm(self):
        password = self.cleaned_data.get('password')
        password_confirm = self.cleaned_data.get('password_confirm')

        if password != password_confirm:
            raise forms.ValidationError("As senhas não coincidem!")
        return password_confirm

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])
        if commit:
            user.save()
        return user

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['full_name', 'bio', 'avatar', 'birth_date', 'location']

    def clean_avatar(self):
        return validate_and_reencode_image(self.cleaned_data.get('avatar'))