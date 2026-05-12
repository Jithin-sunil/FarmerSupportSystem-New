from Basics import views
from django.urls import path,include

urlpatterns = [
path('sum/',views.sum),
path('calculator/',views.calculator),
path('largestsmallest/',views.largestsmallest),
path('rank/',views.rank)
]