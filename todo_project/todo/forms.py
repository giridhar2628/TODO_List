from django import forms
from .models import Task,Category

from .models import Person

class TaskForm(forms.ModelForm):
    assignee = forms.ModelMultipleChoiceField(
    queryset=Person.objects.all(),
    widget=forms.CheckboxSelectMultiple,
    required=False
)

    class Meta:
        model = Task
        fields = '__all__' 
        # fields = [
        #     'Taskname',
        #     'status',
        #     'assignee',
        #     'category',
        #     'due_date',
        #     'priority',
        # ]
        exclude=['completed_at']


        widgets = {
            'Taskname': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter task title'
            }),
            'assignee': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter assignee name'
            }),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'priority': forms.Select(attrs={'class': 'form-select'}),
            'due_date': forms.DateInput(
                format='%Y-%m-%d',
                attrs={'class': 'form-control', 'type': 'date'}
            ),
            
        }
        


   