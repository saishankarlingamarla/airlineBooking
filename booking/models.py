from django.db import models
from django.contrib.auth.models import User

class Flight(models.Model):
    flight_number = models.CharField(max_length=20, unique=True)
    origin = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    departure_time = models.DateTimeField()
    arrival_time = models.DateTimeField()
    seats_available = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.flight_number}: {self.origin} → {self.destination}"

class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    flight = models.ForeignKey(Flight, on_delete=models.CASCADE)
    booked_on = models.DateTimeField(auto_now_add=True)
    seat_count = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.user.username} booked {self.flight}"
