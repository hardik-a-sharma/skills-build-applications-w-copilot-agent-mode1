from django.db import models
from users.models import User

class Activity(models.Model):
	user = models.ForeignKey(User, on_delete=models.CASCADE)
	type = models.CharField(max_length=100)
	duration = models.PositiveIntegerField(help_text='Duration in minutes')
	date = models.DateField()

	def __str__(self):
		return f"{self.user.name} - {self.type} ({self.date})"
