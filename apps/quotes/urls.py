from django.urls import path

from .views import QuoteRandomAPIView

urlpatterns = [
    path("random/", QuoteRandomAPIView.as_view(), name="quote-random"),
]