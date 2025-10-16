from django.urls import path
from .views import trade_symbol,futures_balance

urlpatterns = [
    path("trade/", trade_symbol),
    path("futures_balance/", futures_balance),
]