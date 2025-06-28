from django.db import models
class Battery(models.Model):
    CONDITION_CHOICES = [
        ('good', 'Good'),
        ('needs replacement', 'Needs Replacement'),
    ]

    battery_id = models.CharField(max_length=50)
    charge_status = models.CharField(max_length=50)  # or also use choices
    condition = models.CharField(
        max_length=50,
        choices=CONDITION_CHOICES,
        default='good'  # optional default
    )

    def __str__(self):
        return f"{self.battery_id}"

class Transaction(models.Model):
    battery = models.ForeignKey(Battery, on_delete=models.CASCADE)
    transaction_type = models.CharField(max_length=50, choices=[('IN', 'IN'), ('OUT', 'OUT')])
    timestamp = models.DateTimeField(auto_now_add=True)
