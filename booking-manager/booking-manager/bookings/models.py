from django.db import models


class Booking(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        CONFIRMED = "confirmed", "Confirmed"
        COMPLETED = "completed", "Completed"

    customer = models.CharField(max_length=100)
    service = models.CharField(max_length=100)
    date = models.DateField()
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.PENDING)

    class Meta:
        ordering = ["date", "id"]

    def __str__(self):
        return f"{self.customer}: {self.service}"
