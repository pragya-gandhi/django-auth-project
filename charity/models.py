from django.db import models

class Charity(models.Model):
    donar_name = models.CharField(max_length=100),
    age = models.IntegerField(),
    email=models.EmailField(),
    donation_amount = models.FloatField(),
    payment_status = models.BooleanField(default=False)

def __str__(self):
    return self.donar_name