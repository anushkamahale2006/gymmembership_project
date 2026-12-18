from django.db import models


# Create your models here.
class gym(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    membership_fee = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return self.name