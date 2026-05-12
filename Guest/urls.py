from Guest import views
from django.urls import path,include
app_name="Guest"

urlpatterns = [
path('login/',views.login,name="Login"),
path('userregistration/',views.userregistration,name="UserRegistration"),
path("ajaxplace/",views.ajaxplace,name="ajaxplace"),
path("farmreg/",views.farmreg,name="farmreg"),
path("agricultureofficer/",views.agricultureofficer,name="agricultureofficer"),
path("",views.index,name="index"),
path("forgotpassword/",views.forgotpassword,name="forgotpassword"),
path("otp/",views.otp,name="otp"),
path("newpassword/",views.newpassword,name="newpassword")
]