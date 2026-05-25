

from django.contrib import admin
from django.urls import path

from todosapp.views import home, index




urlpatterns = [
    path("admin/", admin.site.urls),
    # path('', home),
    path("", index, name="Pagina Inicial"),
    path("home/", home, name="home"),
    


]
