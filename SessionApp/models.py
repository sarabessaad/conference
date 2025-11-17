from django.db import models
from django.core.exceptions import ValidationError
from ConferenceApp.models import Conference
from django.core.validators import RegexValidator

room_validator =  RegexValidator(
    regex=r'^[a-zA-Z0-9]+$',
    message="This field should contain only alphabetic and numerical characters"
)


class Session(models.Model):
    title = models.CharField(max_length=30)
    topic = models.CharField(max_length=30)
    session_day = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    room = models.CharField(max_length=30, validators=[room_validator])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    conference = models.ForeignKey(Conference, on_delete=models.CASCADE, related_name='sessions')

    def clean (self):
        if self.end_time <= self.start_time:
            raise ValidationError("End date cannot be earlier that start date")
        if self.conference :
            if (self.session_day <= self.conference.start_date) or (self.session_day >= self.conference.end_date):
                raise ValidationError("session day should be between conference start date and end date")