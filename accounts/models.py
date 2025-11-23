from django.db import models

from django.contrib.auth.models import User


class Account(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    desc = models.TextField()

    def __str__(self):
        return self.user.username
