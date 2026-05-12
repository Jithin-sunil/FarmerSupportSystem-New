from django.db import models
from Guest.models import *
from Administrator.models import *
from Farmer.models import *
from User.models import *
from AgricultureOfficer.models import *

# Create your models here.
class tbl_notification(models.Model):
    noti_title=models.CharField(max_length=50)
    noti_content=models.CharField(max_length=50)
    noti_date=models.DateField()

class tbl_stock(models.Model):
    stock_quantity=models.IntegerField(default=0)
    product_id=models.ForeignKey(tbl_product,on_delete=models.CASCADE)

class tbl_productgallery(models.Model):
    gallery_file=models.FileField(upload_to="Assets/File/User")
    gallery_desc=models.CharField(max_length=50)
    product_id=models.ForeignKey(tbl_product,on_delete=models.CASCADE,null=True)
    vehicle_id=models.ForeignKey(tbl_vehicledetail,on_delete=models.CASCADE,null=True)
