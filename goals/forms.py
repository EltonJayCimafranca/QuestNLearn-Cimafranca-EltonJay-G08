from django import forms
from .models import LearningGoal, Milestone


class LearningGoalForm(forms.ModelForm):
    class Meta:
        model = LearningGoal
        fields = ['skill', 'title', 'description', 'target_date']
        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'e.g. Learn Python Programming'
            }),
            'description': forms.Textarea(attrs={
                'placeholder': 'Describe what you want to achieve',
                'rows': 4
            }),
            'target_date': forms.DateInput(attrs={
                'type': 'date'
            }),
        }

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.user = user

        if user:
            self.fields['skill'].queryset = user.skills.all()

    def clean_skill(self):
        skill = self.cleaned_data['skill']

        if self.user and skill.user_id != self.user.pk:
            raise forms.ValidationError(
                'You can only select your own skills.'
            )
        return skill


class MilestoneForm(forms.ModelForm):
    class Meta:
        model = Milestone
        fields = ['title', 'description', 'due_date']
        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'e.g. Complete Python basics'
            }),
            'description': forms.Textarea(attrs={'rows': 3}),
            'due_date': forms.DateInput(attrs={
                'type': 'date'
            }),
        }