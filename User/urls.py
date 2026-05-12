from User import views
from django.urls import path,include
app_name="User"

urlpatterns = [
path('EditProfile/',views.editprofie,name="EditProfile"),
path('MyProfile/',views.myprofile,name="MyProfile"),
path('ChangePassword/',views.ChangePassword,name="ChangePassword"),
path('HomePage/',views.HomePage,name="HomePage"),
path('AjaxPlace/',views.ajaxplace,name="AjaxPlace"),
path('Complaint/',views.complaint,name="Complaint"),
path('logout/',views.logout,name="logout"),
]