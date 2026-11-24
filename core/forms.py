from django import forms
from .models import Entry

class EntryForm(forms.ModelForm):
    class Meta:
        model = Entry
        fields = ['content', 'mood_score', 'tags']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Как прошел твой день?'}),
            'mood_score': forms.NumberInput(attrs={'min': 1, 'max': 10}),
            'tags': forms.CheckboxSelectMultiple(),
        }