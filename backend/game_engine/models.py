from django.db import models

class GuessGame(models.Model):
    word = models.CharField(max_length=50)
    guessed_letters = models.JSONField(default=list)
    incorrect_guesses = models.IntegerField(default=0)
    max_incorrect_guesses = models.IntegerField()
    status = models.CharField(
        max_length=20,
        choices=[
            ("InProgress", "InProgress"),
            ("Won", "Won"),
            ("Lost", "Lost"),
        ],
        default="InProgress",
    )