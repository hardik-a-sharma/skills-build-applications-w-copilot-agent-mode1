from django.core.management.base import BaseCommand
from users.models import User
from teams.models import Team
from activities.models import Activity
from leaderboard.models import LeaderboardEntry
from workouts.models import Workout

from django.conf import settings
from pymongo import MongoClient

class Command(BaseCommand):
    help = 'Populate the octofit_db database with test data'

    def handle(self, *args, **kwargs):
        # Clear all data
        Activity.objects.all().delete()
        LeaderboardEntry.objects.all().delete()
        Workout.objects.all().delete()
        User.objects.all().delete()
        Team.objects.all().delete()

        # Create teams
        marvel = Team.objects.create(name='Marvel')
        dc = Team.objects.create(name='DC')

        # Create users
        users = [
            User.objects.create(name='Iron Man', email='ironman@marvel.com', team=marvel, is_superhero=True),
            User.objects.create(name='Captain America', email='cap@marvel.com', team=marvel, is_superhero=True),
            User.objects.create(name='Spider-Man', email='spiderman@marvel.com', team=marvel, is_superhero=True),
            User.objects.create(name='Batman', email='batman@dc.com', team=dc, is_superhero=True),
            User.objects.create(name='Superman', email='superman@dc.com', team=dc, is_superhero=True),
            User.objects.create(name='Wonder Woman', email='wonderwoman@dc.com', team=dc, is_superhero=True),
        ]

        # Create activities
        Activity.objects.create(user=users[0], type='Running', duration=30, date='2026-05-01')
        Activity.objects.create(user=users[1], type='Cycling', duration=45, date='2026-05-02')
        Activity.objects.create(user=users[2], type='Swimming', duration=60, date='2026-05-03')
        Activity.objects.create(user=users[3], type='Yoga', duration=40, date='2026-05-01')
        Activity.objects.create(user=users[4], type='Boxing', duration=50, date='2026-05-02')
        Activity.objects.create(user=users[5], type='Pilates', duration=35, date='2026-05-03')

        # Create workouts
        Workout.objects.create(user=users[0], name='Chest Day', duration=50, date='2026-05-01')
        Workout.objects.create(user=users[3], name='Leg Day', duration=55, date='2026-05-01')

        # Create leaderboard entries
        LeaderboardEntry.objects.create(user=users[0], team=marvel, score=100)
        LeaderboardEntry.objects.create(user=users[1], team=marvel, score=90)
        LeaderboardEntry.objects.create(user=users[2], team=marvel, score=80)
        LeaderboardEntry.objects.create(user=users[3], team=dc, score=95)
        LeaderboardEntry.objects.create(user=users[4], team=dc, score=85)
        LeaderboardEntry.objects.create(user=users[5], team=dc, score=75)


        # Ensure unique index on email using pymongo
        client = MongoClient(settings.DATABASES['default']['CLIENT']['host'])
        db = client[settings.DATABASES['default']['NAME']]
        db.users.create_index([('email', 1)], unique=True)

        self.stdout.write(self.style.SUCCESS('octofit_db database populated with test data!'))
