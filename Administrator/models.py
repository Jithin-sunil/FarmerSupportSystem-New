from django.db import models

# Create your models here.
class tbl_district(models.Model):
    district_name=models.CharField(max_length=50)
class tbl_category(models.Model):
    category_name=models.CharField(max_length=50)
class tbl_adminregistration(models.Model):
    admin_name=models.CharField(max_length=50)
    admin_email=models.CharField(max_length=50)
    admin_contact=models.IntegerField(default=0)
    admin_password=models.CharField(max_length=30)
class tbl_brand(models.Model):
    brand_name=models.CharField(max_length=50)
class tbl_employeeregistration(models.Model):
    employeeregistration_name=models.CharField(max_length=50)
    employeeregistration_email=models.CharField(max_length=50)
    employeeregistration_contact=models.IntegerField(default=0)
    employeeregistration_address=models.CharField(max_length=50)
    employeeregistration_password=models.IntegerField(default=0)
class tbl_subcategory(models.Model):
    subcategory_name=models.CharField(max_length=50)
    category=models.ForeignKey(tbl_category,on_delete=models.CASCADE)
class tbl_place(models.Model):
    place_name=models.CharField(max_length=50)
    district=models.ForeignKey(tbl_district,on_delete=models.CASCADE)
class tbl_sellerregistration(models.Model):
    seller_name=models.CharField(max_length=50)
    seller_email=models.CharField(max_length=50)
    seller_contact=models.IntegerField(default=0)
    seller_address=models.CharField(max_length=50)
    seller_photo=models.FileField(upload_to="Assets/File/User")
    seller_proof=models.FileField(upload_to="Assets/File/User")
    seller_place=models.ForeignKey(tbl_place,on_delete=models.CASCADE)
    seller_password=models.IntegerField(default=0)
class tbl_product(models.Model):
    product_name=models.CharField(max_length=50)
    product_description=models.CharField(max_length=50)
    product_price=models.IntegerField(default=0)
    product_photo=models.FileField(upload_to="Assets/File/User")
    product_subcategory=models.ForeignKey(tbl_subcategory,on_delete=models.CASCADE,null=True)
class tbl_insuranceplan(models.Model):
    insurance_name=models.CharField(max_length=50)
    insurance_details=models.CharField(max_length=50)
    insurance_amount=models.IntegerField(default=0)
    insurance_file=models.FileField(upload_to="Assets/File/User", null=True)
    insurance_status=models.IntegerField(default=0)
class tbl_vehicletype(models.Model):
    vehicle_type=models.CharField(max_length=50)
class tbl_vehicledetail(models.Model):
    veh_no=models.CharField(max_length=50)
    veh_features=models.CharField(max_length=50)
    veh_photo=models.FileField(upload_to="Assets/File/User")
    veh_rent=models.IntegerField(default=0)
    vehicletype=models.ForeignKey(tbl_vehicletype,on_delete=models.CASCADE)




