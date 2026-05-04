from django.urls import path
from .views import create_decision , add_option , add_factor , add_score , get_result


urlpatterns = [
    path('decision/', create_decision),
    path('option/', add_option),
    path('factor/', add_factor),
    path('score/' , add_score),
    path('result/<int:decision_id>/' , get_result),
]