from django import forms
from .models import JobVacancy

experience_choices = [
    ('1 year', '1 year'),
    ('2 year', '2 year'),
    ('3 year', '3 year'),
    ('4 year', '4 year'),
    ('5 year', '5 year'),
    ('6 year', '6 year'),
    ('7 year', '7 year'),
    ('8 year', '8 year'),
    ('9 year', '9 year'),
    ('10 year', '10 year'),
    ('10+ year', '10+ year')
]

skill_choices = [
    # Python Stack
    ('Python', 'Python'),
    ('Django', 'Django'),
    ('Flask', 'Flask'),
    # Java Stack
    ('Java', 'Java'),
    ('Spring Boot', 'Spring Boot'),
    ('Hibernate', 'Hibernate'),
    # Frontend
    ('HTML/CSS', 'HTML/CSS'),
    ('JavaScript', 'JavaScript'),
    ('React', 'React'),
    ('Angular', 'Angular'),
    # Database & DevOps
    ('PostgreSQL', 'PostgreSQL'),
    ('MySQL', 'MySQL'),
    ('Docker', 'Docker'),
    ('AWS', 'AWS'),
]

class JobVacancyForm(forms.ModelForm):
    class Meta:
        model = JobVacancy
        fields = '__all__'
        labels = {
            'job_title':'JOB TITLE',
            'salary':'SALARY',
            'experience':'EXPERIENCE',
            'skills':'SKILLS',
            'preferred_skills':'PREFERRED SKILLS',
            'description':'DESCRIPTION',
            'is_open':'IS_OPEN'
        }
        widgets = {
            'job_title':forms.TextInput(attrs={
                'placeholder':'Add Designation'
            }),
            'experience':forms.Select(choices=experience_choices),
            'skills':forms.CheckboxSelectMultiple(choices=skill_choices),
            'preferred_skills':forms.TextInput(attrs={
                'placeholder':'E.g.,Python,Java'
            }),
            'description':forms.Textarea(attrs={
                'placeholder':'About Designation.......',
                'rows':'3'
            })
        }