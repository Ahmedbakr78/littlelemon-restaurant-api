from django.db import models


class MenuItem(models.Model):
    title = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    inventory = models.SmallIntegerField(default=0)

    class Meta:
        ordering = ['id']

    def __str__(self):
        return f'{self.title} : {str(self.price)}'


class Booking(models.Model):
    name = models.CharField(max_length=255)
    no_of_guests = models.SmallIntegerField(default=1)
    booking_date = models.DateTimeField()

    class Meta:
        ordering = ['id']

    def __str__(self):
        return f'{self.name} for {self.no_of_guests} guests on {self.booking_date}'
