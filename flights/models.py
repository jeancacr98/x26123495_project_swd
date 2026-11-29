#Django ORM to define tables in the DB
from django.db import models  
#Input sanitization with validator
from django.core.validators import RegexValidator

#Creation of the tables in SQLite

# No special chatacters/numbers or potential XSS/injection payloads
LETTERS_VALIDATOR = RegexValidator(
    regex=r'^[a-zA-Z\sáéíóúÁÉÍÓÚñÑ]+$',
    message='Only letters and spaces are allowed. No special characters or numbers.'
)

# No special chatacters/symbols/spaces or potential XSS/injection payloads
ALPHANUMERIC_VALIDATOR = RegexValidator(
    regex=r'^[a-zA-Z0-9]+$',
    message='Only letters and numbers are allowed. No special characters, symbols, or spaces.'
)

#Flight class with attributes
class Flight(models.Model):
    flight_number = models.CharField(
        max_length=20,
        unique=True, #prevents duplicate flight number
        validators=[ALPHANUMERIC_VALIDATOR],
        help_text="Unique alphanumeric flight code (e.g., EI105)."
    )
    origin = models.CharField(
        max_length=100,
        validators=[LETTERS_VALIDATOR], 
        help_text="Departure city (e.g., Dublin)."
    )
    destination = models.CharField(
        max_length=100,
        validators=[LETTERS_VALIDATOR],
        help_text="Arrival city (e.g., Madrid)."
    )
    departure_date = models.DateField(
        help_text="Scheduled departure date."
    )

    def __str__(self):
        return f"{self.flight_number} ({self.origin} -> {self.destination})"

#Passenger class with attributes
class Passenger(models.Model):
    #Boarding states
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Boarded', 'Boarded'),
        ('Cancelled', 'Cancelled'),
    ]

    #ForeignKey each passenger to a flight
    flight = models.ForeignKey(
        Flight,
        on_delete=models.CASCADE, #delete if the flight is deleted
        related_name='passengers',
        help_text="Select the assigned flight."
    )
    full_name = models.CharField(
        max_length=150,
        validators=[LETTERS_VALIDATOR],
        help_text="Passenger's full legal name."
    )
    seat_number = models.CharField(
        max_length=10,
        validators=[ALPHANUMERIC_VALIDATOR],
        help_text="Assigned seat code (e.g., 14B)."
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending',
        help_text="Current boarding status of the passenger."
    )

    def __str__(self):
        return f"{self.full_name} - {self.flight.flight_number} ({self.seat_number})"