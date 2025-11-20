from django.urls import path
from .views import index, market

urlpatterns = [
    path('', index, name="homepage"),
    path('market/', market, name="marketpage"),

]


