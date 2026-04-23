from django.db import models

# Create your models here.
class RoomType(models.Model):
    name = models.CharField(max_length=20, unique=True)
    capacity = models.PositiveIntegerField()
    description = models.TextField()
    base_price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name


class Room(models.Model):
    number = models.CharField(max_length=10, unique=True)
    room_type = models.ForeignKey(RoomType, on_delete=models.PROTECT)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"Room {self.number} ({self.room_type.name})"

    def get_price(self):
        return self.room_type.base_price'
