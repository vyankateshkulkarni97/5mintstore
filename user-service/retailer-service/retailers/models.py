from django.db import models


class Retailer(models.Model):

    STATUS_CHOICES = (
        ('active', 'Active'),
        ('inactive', 'Inactive'),
        ('blocked', 'Blocked'),
    )

    user_id = models.IntegerField()
    # reference from user-service

    store_name = models.CharField(max_length=255)

    owner_name = models.CharField(max_length=255)

    phone = models.CharField(max_length=15)

    email = models.EmailField()

    address = models.TextField()

    city = models.CharField(max_length=100)

    state = models.CharField(max_length=100)

    pincode = models.CharField(max_length=10)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='active'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.store_name


class StoreTiming(models.Model):

    retailer = models.ForeignKey(
        Retailer,
        on_delete=models.CASCADE,
        related_name='timings'
    )

    open_time = models.TimeField()

    close_time = models.TimeField()

    is_open = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.retailer.store_name}"