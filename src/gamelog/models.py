from django.db import models
from django.contrib.auth.models import User


class UserGameList(models.Model):
    # stores a game in a user's list with a status

    STATUS_CHOICES = [
        ('playing', 'Playing'),
        ('completed', 'Completed'),
        ('wishlist', 'Wishlist'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='game_list')
    rawg_id = models.IntegerField()
    game_title = models.CharField(max_length=255)
    cover_image = models.URLField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'rawg_id')
        ordering = ['-date_added']

    def __str__(self):
        return f'{self.user.username} - {self.game_title} ({self.status})'