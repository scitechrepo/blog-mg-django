
from django import forms
from .models import Post

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'poster', 'slug', 'body']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'border-2 border-gray-400 rounded px-3 py-2 w-full focus:outline-none focus:ring-2 focus:ring-purple-500'
            }),
            'poster': forms.TextInput(attrs={
                'class': 'border-2 border-gray-400 rounded px-3 py-2 w-full focus:outline-none focus:ring-2 focus:ring-purple-500'
            }),
            'slug': forms.TextInput(attrs={
                'class': 'border-2 border-gray-400 rounded px-3 py-2 w-full focus:outline-none focus:ring-2 focus:ring-purple-500'
            }),
            'body': forms.Textarea(attrs={
                'class': 'border-2 border-gray-400 rounded px-3 py-2 w-full h-40 resize-y focus:outline-none focus:ring-2 focus:ring-purple-500'
            }),
        }
