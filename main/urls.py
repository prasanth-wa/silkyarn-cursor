from django.urls import path
from . import views

urlpatterns = [
    # Home
    path('', views.home, name='home'),
    
    # Authentication
    path('register/', views.register_view, name='register'),
    
    # Inventory URLs
    path('inventory/add-stock/', views.add_stock, name='add_stock'),
    path('inventory/view-stock/', views.view_stock, name='view_stock'),
    path('inventory/monthly-stock/', views.monthly_stock, name='monthly_stock'),
    path('inventory/export-pdf/', views.export_stock_pdf, name='export_stock_pdf'),
    
    # Track URLs
    path('track/booking-material/', views.booking_material, name='booking_material'),
    path('track/track-material/', views.track_material, name='track_material'),
    path('track/update-status/<int:booking_id>/', views.update_booking_status, name='update_booking_status'),
    
    # Expense URLs
    path('expense/add/', views.add_expense, name='add_expense'),
    path('expense/view/', views.view_expenses, name='view_expenses'),
    path('expense/export-pdf/', views.export_expenses_pdf, name='export_expenses_pdf'),
    
    # Accounts URLs
    path('accounts/balance/', views.current_balance, name='current_balance'),
    path('accounts/statement/', views.statement, name='statement'),
    path('accounts/pending/', views.payment_pending, name='payment_pending'),
    path('accounts/mark-paid/<int:payment_id>/', views.mark_payment_paid, name='mark_payment_paid'),
    
    # Management URLs
    path('management/timing/', views.user_timing, name='user_timing'),
    path('management/logs/', views.entry_log, name='entry_log'),
    path('management/company/', views.company_details, name='company_details'),
]