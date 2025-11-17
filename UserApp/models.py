import uuid
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator
from django.core.exceptions import ValidationError
import random, string
from django.utils.crypto import get_random_string


def validateEmail(value):
    allowed_domains = ['esprit.tn', 'univ.tn', 'mit.edu', 'ox.ac.uk']
    domain=value.split('@')[-1]
    if domain not in allowed_domains:
        raise ValidationError(f"Email domain '{domain}' is not allowed. Allowed domain are: {', '.join(allowed_domains)}")

name_validator =  RegexValidator(
    regex=r'^[a-zA-Z\s]+$',
    message="This field should contain only alphabetic letters and spaces"
)
class User(AbstractUser):
    
    ROLE_CHOICES = [
        ("participant", "Participant"),
        ("organisateur", "Organisateur"),
        ("comite", "Membre du comité scientifique"),
    ]

    user_id = models.CharField(primary_key=True,max_length=8,unique=True,editable=False )
    first_name=models.CharField(max_length=150, blank=True, validators=[name_validator])
    last_name= models.CharField(max_length=150, blank=True, validators=[name_validator])
    role = models.CharField(max_length=20,choices=ROLE_CHOICES)
    email = models.EmailField(unique=True, validators=[validateEmail])
    affiliation=models.CharField(max_length=20,blank=True, null=True)
    nationality=models.CharField(max_length=20,blank=True, null=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now_add=True)
    #conference=models.ForeignKey(Conference, on_delete=models)

    def save(self, *args, **kwargs):
        if not self.user_id:
            while True : 
                random=get_random_string(4, allowed_chars=string.ascii_uppercase + string.digits)
                id = f"USER{random}"
                if not User.objects.filter(user_id=id).exists:
                    self.user_id=id
                    break
        super().save(*args, **kwargs)

