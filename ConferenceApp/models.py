from django.utils import timezone
from django.db import models
from django.core.validators import MinLengthValidator, FileExtensionValidator,RegexValidator
from django.core.exceptions import ValidationError

from UserApp.models import User

name_validator =  RegexValidator(
    regex=r'^[a-zA-Z\s]+$',
    message="This field should contain only alphabetic letters and spaces"
)

def key_validator (keywords):
    words= keywords.split(",")
    if (len(words)>10):
        raise ValidationError("keywords should be less than 10")


class Conference(models.Model):
    THEME_CHOICES = [
        ("CS_AI", "Computer Science & Artificial Intelligence"),
        ("SCI_ENG", "Science & Engineering"),
        ("SOC_EDU", "Social Sciences & Education"),
        ("INTERDISC", "Interdisciplinary Themes"),
    ]
    name = models.CharField(max_length=30, validators=[name_validator]) 
    theme = models.CharField(max_length=30,choices=THEME_CHOICES) 
    location = models.CharField(max_length=30)
    start_date=models.DateField()
    end_date=models.DateField()
    description=models.TextField(validators=[MinLengthValidator(30,"Description must be at least 30 characters long.")])
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
    def clean (self):
        if self.end_date <= self.start_date:
            raise ValidationError("End date cannot be earlier that start date")

class Submission(models.Model):
    STATUS_CHOICES = [
        ('A', "Submitted"),
        ('B', "Under Review"),
        ('C', "Accepted"),
        ('D', "Rejected"),
    ]
    title = models.CharField(max_length=100)
    abstract = models.TextField()
    keywords = models.CharField(max_length=200, validators=[key_validator])
    paper = models.FileField(upload_to="papers/", validators=[FileExtensionValidator(allowed_extensions=["pdf"])])
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='A')
    submission_date = models.DateField(auto_now_add=True)
    payed = models.BooleanField(default=False)
    inscription = models.BooleanField(default=False)
    conference = models.ForeignKey(Conference, on_delete=models.CASCADE, related_name='submissions')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='submissions')

    def clean(self):
        if self.conference :
            if timezone.now().date() >= self.conference.start_date:
                raise ValidationError(" la Soumission ne peut être faite que pour des conférences à venir")
            
            sub_today= Submission.objects.filter(user=self.user, submission_date=timezone.now().date()).count()
            if not self.pk and sub_today>=3:
                raise ValidationError("3 soumissions max par jour")
            super().clean()

class OrganizingCommittee(models.Model):
    ROLES_CHOICES = [
        ('chair', 'Chair'),
        ('co-chair', 'Co-chair'),
        ('member', 'Member'),
    ]
    user = models.ForeignKey('UserApp.User', on_delete=models.CASCADE)
    conference = models.ForeignKey(Conference, on_delete=models.CASCADE, related_name='committee_members')
    committee_role = models.CharField(max_length=20, choices=ROLES_CHOICES)
    date_joined = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


