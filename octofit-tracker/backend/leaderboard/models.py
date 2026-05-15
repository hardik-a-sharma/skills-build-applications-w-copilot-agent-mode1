from django.db import models
from users.models import User
from teams.models import Team

class LeaderboardEntry(models.Model):
	user = models.ForeignKey(User, on_delete=models.CASCADE)
	team = models.ForeignKey(Team, on_delete=models.CASCADE)
	score = models.IntegerField()

	def __str__(self):
		return f"{self.user.name} ({self.team.name}): {self.score}"
