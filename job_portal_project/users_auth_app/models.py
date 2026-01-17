from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.


class CustomUserModels(AbstractUser):
    USER_TYPE=[
        ('admin', 'Admin')
        ('employer', 'Employer')
        ('candidate', 'Candidate')
    ]
    phone_no=models.CharField(max_length=20, null=True)
    user_type=models.CharField(choices=USER_TYPE, max_length=50, null=True)

    def __str__(self):
        return self.username
    

class PendingAccountModel(models.Model):
    USER_TYPE=[
        ('employer', 'Employer')
        ('candidate', 'Candidate')
    ]
    PENDING_STATUS=[
        ('pending' , 'Pending')
        ('accept' , 'Accept')
        ('rejected', 'Rejected')
    ]
    username=models.CharField(max_length=50, null=True)
    email=models.EmailField(null=True)
    phone_no=models.CharField(max_length=50, null=True)
    pending_status=models.CharField(choices=PENDING_STATUS, max_length=50, null=True)

    def __str__(self):
        return self.username
    

        


    

