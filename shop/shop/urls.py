from django.contrib import admin
from django.urls import path, include   # ✅ include will help link app urls

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('studentapp.urls')),  # ✅ point root URL to studentapp
]
