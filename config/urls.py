from django.contrib import admin
from django.urls import path
from feedback.views import bosh_sahifa, like_bosish

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', bosh_sahifa, name='bosh_sahifa'),
    path('like/<int:pk>/', like_bosish, name='like_bosish'),
]
