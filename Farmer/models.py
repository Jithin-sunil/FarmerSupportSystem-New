from django.db import models
from Guest.models import *
from Administrator.models import *
from Farmer.models import *
from User.models import *
from AgricultureOfficer.models import *
# Create your models here.

class tbl_feedback(models.Model):
    feedback_content=models.CharField(max_length=50)
    feedback_date=models.DateField(auto_now_add=True)
    farmer_id=models.ForeignKey(tbl_farmerreg,on_delete=models.CASCADE)

class tbl_apply(models.Model):
    apply_file=models.FileField(upload_to="Assets/File/User")
    apply_details=models.CharField(max_length=50)
    apply_amount=models.IntegerField(default=0)
    apply_status=models.IntegerField(default=0)
    farmer_id=models.ForeignKey(tbl_farmerreg,on_delete=models.CASCADE)
    officer_id=models.ForeignKey(tbl_agricultureofficer,on_delete=models.CASCADE)
    plan_id=models.ForeignKey(tbl_insuranceplan,on_delete=models.CASCADE,null=True)
    claim_file=models.FileField(upload_to="Assets/File/User", null=True)
    claim_details=models.CharField(max_length=50, null=True)
    claim_amount=models.IntegerField(default=0)
    claim_status=models.IntegerField(default=0)

class tbl_booking(models.Model):
    booking_date=models.DateField(auto_now_add=True)
    farmer_id=models.ForeignKey(tbl_farmerreg,on_delete=models.CASCADE)
    booking_status=models.IntegerField(default=0)
    booking_amount=models.IntegerField(default=0)
    officer_id=models.ForeignKey(tbl_agricultureofficer,on_delete=models.CASCADE,null=2)

class tbl_cart(models.Model):
    booking_id=models.ForeignKey(tbl_booking,on_delete=models.CASCADE)
    cart_quantity=models.IntegerField(default=0)
    cart_status=models.IntegerField(default=0)
    product_id=models.ForeignKey(tbl_product,on_delete=models.CASCADE)


class tbl_rating(models.Model):
    rating=models.IntegerField(default=0)
    content=models.CharField(max_length=50)
    date=models.DateField(auto_now_add=True)
    product_id=models.ForeignKey(tbl_product,on_delete=models.CASCADE,null=True)
    vehicle_id=models.ForeignKey(tbl_vehicledetail,on_delete=models.CASCADE,null=True)
    farmer_id=models.ForeignKey(tbl_farmerreg,on_delete=models.CASCADE)

class tbl_vehiclebooking(models.Model):
    vehicle_id=models.ForeignKey(tbl_vehicledetail,on_delete=models.CASCADE)
    vbook_date=models.DateField(auto_now_add=True)
    farmer_id=models.ForeignKey(tbl_farmerreg,on_delete=models.CASCADE)
    vbook_status=models.IntegerField(default=0)
    vbook_amount=models.IntegerField(default=0)

    