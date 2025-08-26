from django.db import models
from django.utils import timezone

# Create your models here.
class Contact(models.Model):
    first_name = models.CharField(max_length=50, default='', verbose_name="First Name")
    last_name = models.CharField(max_length=50, default='', verbose_name="Last Name")
    email = models.EmailField(max_length=100, default='', verbose_name="Email Address")
    phone = models.CharField(max_length=15, blank=True, null=True, verbose_name="Phone Number")
    subject = models.CharField(max_length=200, default='', verbose_name="Subject")
    message = models.TextField(default='', verbose_name="Message")
    date_created = models.DateTimeField(default=timezone.now, verbose_name="Date Submitted")
    is_read = models.BooleanField(default=False, verbose_name="Mark as Read")
    
    class Meta:
        verbose_name = "Contact Message"
        verbose_name_plural = "Contact Messages"
        ordering = ['-date_created']  # Show newest first
    
    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.subject}"
    
    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"
