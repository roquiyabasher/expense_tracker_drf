from django.urls import path
from .views import *
urlpatterns = [
    path('register/',Registration.as_view(),),
    path('login/',Login.as_view(),),
    path('getuser/',getUser.as_view(),),
    path('category/',CategoryView.as_view(),),
    path('category/<int:pk>/',CategoryDetailView.as_view(),),
    path('income/',IncomeView.as_view(),),
    path('income/<int:pk>/',IncomeDetailView.as_view(),),
    path('expense/',ExpenseView.as_view(),),
    path('expense/<int:pk>/',ExpenseDetailView.as_view(),),
    path('logout/',logout.as_view(),),
    path('total/',UserTotalexpense.as_view())
]