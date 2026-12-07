from django.contrib import admin
from django.urls import path
from feedback.views import bosh_sahifa

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', bosh_sahifa, name='bosh_sahifa'),
]
