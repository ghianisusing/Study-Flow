from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import UserProfile


class RegisterForm(UserCreationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({"class": "form-control"})

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]


class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["username", "email"]
        widgets = {
            "username": forms.TextInput(attrs={"class": "form-control"}),
            "email": forms.EmailInput(attrs={"class": "form-control"}),
        }


class UserProfileForm(forms.ModelForm):
    due_soon_days = forms.IntegerField(min_value=1, max_value=30)

    class Meta:
        model = UserProfile
        fields = ["dark_mode", "due_soon_days"]
        widgets = {
            "dark_mode": forms.CheckboxInput(attrs={"class": "form-check-input"}),
            "due_soon_days": forms.NumberInput(
                attrs={"class": "form-control", "min": 1, "max": 30}
            ),
        }
