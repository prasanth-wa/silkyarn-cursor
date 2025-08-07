from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'main'

urlpatterns = [
    # Dashboard
    path('', views.dashboard, name='dashboard'),
    
    # Authentication
    path('login/', auth_views.LoginView.as_view(template_name='main/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    
    # Inventory Module
    path('inventory/add-stock/', views.add_stock, name='add_stock'),
    path('inventory/view-stock/', views.view_stock, name='view_stock'),
    path('inventory/monthly-stock/', views.monthly_stock, name='monthly_stock'),
    path('inventory/export-pdf/', views.export_inventory_pdf, name='export_inventory_pdf'),
    
    # Track Module
    path('track/booking-material/', views.booking_material, name='booking_material'),
    path('track/track-material/', views.track_material, name='track_material'),
    
    # Expense Module
    path('expense/add-expenses/', views.add_expenses, name='add_expenses'),
    path('expense/view-summary/', views.view_expenses, name='view_expenses'),
    path('expense/export-pdf/', views.export_expense_pdf, name='export_expense_pdf'),
    
    # Accounts Module
    path('accounts/current-balance/', views.current_balance, name='current_balance'),
    path('accounts/statement/', views.statement, name='statement'),
    path('accounts/payment-pending/', views.payment_pending, name='payment_pending'),
    path('accounts/export-pdf/', views.export_account_pdf, name='export_account_pdf'),
    
    # Management Module
    path('management/user-timing/', views.user_timing, name='user_timing'),
    path('management/entry-log/', views.entry_log, name='entry_log'),
    path('management/company-details/', views.company_details, name='company_details'),
]