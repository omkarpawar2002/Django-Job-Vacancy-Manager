from django.db import models

# Create your models here.
# class JobVacancy(models.Model):
#     job_id = models.IntegerField(primary_key=True)
#     job_title = models.CharField(max_length=100,null=False)
#     salary = models.FloatField(null=False)
#     experience = models.CharField(max_length=50,null=False)
#     skills = models.CharField(max_length=100,null=False)
#     description = models.TextField()
#     preffered_skills = models.CharField(max_length=100,null=False)
#     is_open = models.BooleanField()
#     created_at = models.DateTimeField(auto_now_add=True)

class JobVacancy(models.Model):
    job_title = models.CharField(max_length=100)
    salary = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    experience = models.CharField(max_length=50)
    skills = models.CharField(max_length=100)
    preferred_skills = models.CharField(max_length=100)
    description = models.TextField()
    is_open = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.job_title

