from django import forms
from .models import Profile
from django.contrib.auth import get_user_model

User = get_user_model()


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['phone', 'preferred_city', 'bio', 'avatar']
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4, 'class': 'w-full rounded-md bg-slate-800 border border-slate-700 p-2 text-slate-100'})
        }


class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'w-full rounded-md bg-slate-800 border border-slate-700 p-2 text-slate-100'}),
            'last_name': forms.TextInput(attrs={'class': 'w-full rounded-md bg-slate-800 border border-slate-700 p-2 text-slate-100'}),
            'email': forms.EmailInput(attrs={'class': 'w-full rounded-md bg-slate-800 border border-slate-700 p-2 text-slate-100'}),
        }
