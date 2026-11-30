
from django import forms
from .models import Skill


class SkillForm(forms.ModelForm):

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.user = user

    class Meta:
        model = Skill
        fields = ['name', 'description', 'category']

        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'e.g. Python Programming'
            }),
            'description': forms.Textarea(attrs={
                'placeholder': 'What do you want to learn?',
                'rows': 4
            }),
        }

    def clean_name(self):
        name = self.cleaned_data['name'].strip()

        if not name:
            raise forms.ValidationError(
                'Skill name cannot be empty.'
            )

        if self.user:
            existing = Skill.objects.filter(
                user=self.user,
                name__iexact=name
            ).exclude(pk=self.instance.pk)

            if existing.exists():
                raise forms.ValidationError(
                    'You already have a skill with this name.'
                )

        return name
