from django.urls import path
from . import views

urlpatterns = [
    path('', views.battery_list, name='battery_list'),
    path('battery/add/', views.battery_form, name='battery_add'),
    path('battery/<int:id>/', views.battery_form, name='battery_edit'),
    path('transactions/', views.transaction_list, name='transaction_list'),
    path('transaction/add/', views.add_transaction, name='transaction_add'),
    path('report/csv/', views.report_csv, name='report_csv'),
    path('report/pdf/', views.report_pdf, name='report_pdf'),
]
