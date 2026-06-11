
from django.contrib import admin
from django.urls import path
from fintech.views import komputer

urlpatterns = [
    path('admin/', admin.site.urls),
    path('komputer/',komputer),
]
