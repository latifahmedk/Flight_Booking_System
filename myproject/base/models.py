from django.db import models

class Flight(models.Model):
    name = models.CharField(max_length=100)
    num = models.CharField(max_length=10)
    source = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    departure_time = models.CharField(max_length=50)
    date = models.CharField(max_length=50)
    price = models.IntegerField()
    is_deleted = models.BooleanField(default=False)

    def __str__(self):
        return self.name

class Booking(models.Model):
    # Link to Flight
    flight = models.ForeignKey(Flight, on_delete=models.CASCADE)
    
    # Passenger Details
    passenger_name = models.CharField(max_length=100)
    passenger_email = models.EmailField()
    passenger_age = models.IntegerField(default=18) # Added Age
    
    # Booking Status
    status = models.CharField(max_length=20, default='Confirmed')

    def __str__(self):
        return f"{self.passenger_name} - {self.flight.name}"