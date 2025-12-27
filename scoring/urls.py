from django.urls import path
from .views import CreditScoreAPIView

urlpatterns = [
    path('predict/', CreditScoreAPIView.as_view(), name='credit-score')
]
