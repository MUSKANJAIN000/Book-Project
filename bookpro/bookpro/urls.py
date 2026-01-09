
from django.contrib import admin
from django.urls import path,include
from b1.views import *
urlpatterns = [
    path('admin/', admin.site.urls),
    path('b1/',index,name="index"),
    path('registration/',registration,name="registration"),
    path('insert/',insert,name="insert"),
    path('display/',display,name="display"),
    path('delete/<int:id>',delete,name="delete"),
    path('edit/<int:id>',edit,name="edit"),
    path('edit1/<int:id>',edit1,name="edit1"),
    path('api/',include('b1.api.urls'))
]
