from django.contrib import admin
from djano.urls import path, include

from main import urls
from main.urls import urlpatterns

urlpatterns = [
    path('app/', include('main.urls'))
]