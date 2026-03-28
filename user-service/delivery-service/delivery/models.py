from django.db import models


class DeliveryBoy(models.Model):

    STATUS_CHOICES = (
        ('available', 'Available'),
        ('busy', 'Busy'),
        ('offline', 'Offline'),
    )

    user_id = models.IntegerField()  
    # reference from user-service

    name = models.CharField(max_length=200)

    phone = models.CharField(max_length=15)

    vehicle_number = models.CharField(max_length=50, blank=True, null=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='available'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class DeliveryAssignment(models.Model):

    STATUS_CHOICES = (
        ('assigned', 'Assigned'),
        ('picked_up', 'Picked Up'),
        ('on_the_way', 'On The Way'),
        ('delivered', 'Delivered'),
    )

    order_id = models.IntegerField()

    delivery_boy = models.ForeignKey(
        DeliveryBoy,
        on_delete=models.CASCADE,
        related_name='deliveries'
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='assigned'
    )

    assigned_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Order {self.order_id}"