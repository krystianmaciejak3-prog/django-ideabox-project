from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User


class Idea(models.Model):
    class Status(models.TextChoices):
        NEW = 'new', 'New'
        REVIEW = 'review', 'Review'
        ACCEPTED = 'accepted', 'Accepted'
        REJECTED = 'rejected', 'Rejected'
        ARCHIVED = 'archived', 'Archived'

    title = models.CharField(max_length=200)
    description = models.TextField()
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.REVIEW
    )
    created_at = models.DateTimeField(auto_now_add=True)
def __str__(self):
        return self.title


class Vote(models.Model):
    idea = models.ForeignKey(Idea, on_delete=models.CASCADE, related_name='votes')
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('idea', 'user')

    def __str__(self):
        return f'{self.user.username} -> {self.idea.title}'