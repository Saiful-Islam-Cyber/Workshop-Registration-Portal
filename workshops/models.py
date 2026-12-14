import secrets
from django.db import models

class Workshop(models.Model):
    workshop_code = models.CharField(max_length=20, unique=True)
    title = models.CharField(max_length=200)
    description = models.TextField()
    duration = models.CharField(max_length=100)
    venue = models.CharField(max_length=200)
    scheduled_date = models.DateField()
    registration_open = models.BooleanField(default=True)

    class Meta:
        ordering = ['scheduled_date', 'workshop_code']

    def __str__(self):
        return f"{self.workshop_code} - {self.title}"

class Registration(models.Model):
    STATUS_PENDING = 'Pending'
    STATUS_CONFIRMED = 'Confirmed'
    STATUS_CANCELLED = 'Cancelled'

    STATUS_CHOICES = [
        (STATUS_PENDING, 'Pending'),
        (STATUS_CONFIRMED, 'Confirmed'),
        (STATUS_CANCELLED, 'Cancelled'),
    ]

    registration_id = models.CharField(max_length=12, unique=True, editable=False)
    full_name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    workshop = models.ForeignKey(
        Workshop,
        on_delete=models.PROTECT,
        related_name='registrations'
    )
    message = models.TextField(blank=True)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_PENDING
    )
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-submitted_at']

    @staticmethod
    def generate_unique_id():
        while True:
            code = f"REG-{secrets.token_hex(4).upper()}"
            if not Registration.objects.filter(registration_id=code).exists():
                return code

    def save(self, *args, **kwargs):
        if not self.registration_id:
            self.registration_id = self.generate_unique_id()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.registration_id} ({self.full_name})"
