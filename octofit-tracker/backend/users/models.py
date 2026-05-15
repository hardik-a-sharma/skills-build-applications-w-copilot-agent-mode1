from django.db import models

class User(models.Model):
	name = models.CharField(max_length=100)
	email = models.EmailField(unique=True)
	team = models.ForeignKey('teams.Team', on_delete=models.SET_NULL, null=True, blank=True)
	is_superhero = models.BooleanField(default=False)

	def __str__(self):
		return self.name
