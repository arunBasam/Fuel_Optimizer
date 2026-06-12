from django.db import models


class CityCoordinate(models.Model):
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=10)

    latitude = models.FloatField()
    longitude = models.FloatField()

    class Meta:
        unique_together = ("city", "state")

    def __str__(self):
        return f"{self.city}, {self.state}"