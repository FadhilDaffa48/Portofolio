from django import forms
from django.forms import ModelForm
from mainpage import models

class AchievementsForm(ModelForm):
    class Meta:
        model = models.Achievements
        fields = ['title', 'description', 'image']
        widgets = {
            "title": forms.TextInput(attrs={
                "class": "w-full rounded-md bg-white px-3 py-2 text-gray-900 focus:outline-none focus:ring-2 focus:ring-purple-600",
                "placeholder": "Enter title",
            }),
            "description": forms.Textarea(attrs={
                "class": "w-full rounded-md bg-white px-3 py-2 h-40 resize-none text-gray-900 focus:outline-none focus:ring-2 focus:ring-purple-600",
                "placeholder": "Write description...",
            }),
            "image": forms.ClearableFileInput(attrs={
                "class": "block w-full text-sm text-gray-200 file:mr-4 file:py-2 file:px-4 file:rounded file:border-0 file:text-sm file:font-bold file:bg-purple-800/60 file:text-white hover:file:bg-purple-700",
            }),
        }