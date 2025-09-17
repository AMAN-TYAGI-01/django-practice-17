from django.db import models

# Create your models here.

class Practice(models.Model):
    pra_name=models.CharField(max_length=44)
    pra_contact=models.IntegerField()
    pra_email=models.EmailField()
    pra_password=models.CharField(max_length=44)
    