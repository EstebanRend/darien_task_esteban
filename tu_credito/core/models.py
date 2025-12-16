from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from datetime import date

class Bank(models.Model):
    class BankType(models.TextChoices):
        PRIVATE = "PRIVADO", "Private"
        GOVERNMENT = "GOBIERNO", "Government"

    name = models.CharField(max_length=200)
    type = models.CharField(max_length=20, choices=BankType.choices)
    address = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return self.name

class Client(models.Model):
    class PersonType(models.TextChoices):
        NATURAL = "NATURAL", "Natural"
        LEGAL = "JURIDICO", "Legal entity"

    full_name = models.CharField(max_length=200)
    birth_date = models.DateField()
    age = models.PositiveIntegerField(null=True, blank=True, validators=[MinValueValidator(1), MaxValueValidator(99)])
    nationality = models.CharField(max_length=100, blank=True)
    address = models.CharField(max_length=255, blank=True)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    person_type = models.CharField(max_length=20, choices=PersonType.choices, default=PersonType.NATURAL)
    bank = models.ForeignKey(Bank, on_delete=models.PROTECT, related_name="clients", null=True, blank=True)

    def __str__(self):
        return self.full_name

    @staticmethod
    def calc_age(birth_date: date) -> int:
        today = date.today()
        years = today.year - birth_date.year
        if (today.month, today.day) < (birth_date.month, birth_date.day):
            years -= 1
        return years

class Credit(models.Model):
    class CreditType(models.TextChoices):
        AUTO = "AUTOMOTRIZ", "Automotive"
        MORTGAGE = "HIPOTECARIO", "Mortgage"
        COMMERCIAL = "COMERCIAL", "Commercial"

    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name="credits")
    description = models.CharField(max_length=255)
    min_payment = models.DecimalField(max_digits=12, decimal_places=2)
    max_payment = models.DecimalField(max_digits=12, decimal_places=2)
    term_months = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    created_at = models.DateTimeField(auto_now_add=True)
    bank = models.ForeignKey(Bank, on_delete=models.PROTECT, related_name="credits")
    credit_type = models.CharField(max_length=20, choices=CreditType.choices)

    def __str__(self):
        return f"{self.client.full_name} - {self.description}"
