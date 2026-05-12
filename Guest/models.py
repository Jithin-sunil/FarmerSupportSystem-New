from django.db import models
from Administrator.models import *

class tbl_userregistration(models.Model):
    user_name=models.CharField(max_length=50)
    user_email=models.CharField(max_length=50)
    user_contact=models.IntegerField(default=0)
    user_address=models.CharField(max_length=50)
    user_dob=models.DateField()
    user_photo=models.FileField(upload_to="Assets/File/User")
    user_proof=models.FileField(upload_to="Assets/File/User")
    user_place=models.ForeignKey(tbl_place,on_delete=models.CASCADE)
    user_password=models.CharField(max_length=50)
class tbl_farmerreg(models.Model):
    farmer_name=models.CharField(max_length=50)
    farmer_email=models.CharField(max_length=50)
    farmer_contact=models.IntegerField(default=0)
    farmer_address=models.CharField(max_length=50)
    farmer_photo=models.FileField(upload_to="Assets/File/User")
    farmer_place=models.ForeignKey(tbl_place,on_delete=models.CASCADE)
    farmer_password=models.CharField(max_length=50)
    farmer_status=models.IntegerField(default=0)
class tbl_agricultureofficer(models.Model):
    officer_name=models.CharField(max_length=50)
    officer_email=models.CharField(max_length=50)
    officer_contact=models.CharField(max_length=50)
    officer_address=models.CharField(max_length=50)
    officer_photo=models.FileField(upload_to="Assets/File/User")
    officer_proof=models.FileField(upload_to="Assets/File/User")
    officer_place=models.ForeignKey(tbl_place,on_delete=models.CASCADE)
    officer_password=models.CharField(max_length=50)
    officer_status=models.IntegerField(default=0)
    