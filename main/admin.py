from django.contrib import admin
from .models import (
    Category, Stock, Material, Vendor, MaterialBooking,
    ExpenseCategory, Expense, Transaction, PaymentPending,
    UserTiming, EntryLog, CompanyDetails
)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'description', 'created_at']
    search_fields = ['name', 'description']

@admin.register(Stock)
class StockAdmin(admin.ModelAdmin):
    list_display = ['product_name', 'category', 'quantity', 'price', 'date_added', 'added_by']
    list_filter = ['category', 'date_added', 'added_by']
    search_fields = ['product_name']
    date_hierarchy = 'date_added'

@admin.register(Material)
class MaterialAdmin(admin.ModelAdmin):
    list_display = ['name', 'material_type', 'description']
    list_filter = ['material_type']
    search_fields = ['name', 'description']

@admin.register(Vendor)
class VendorAdmin(admin.ModelAdmin):
    list_display = ['name', 'contact_person', 'phone', 'email', 'created_at']
    search_fields = ['name', 'contact_person', 'phone', 'email']

@admin.register(MaterialBooking)
class MaterialBookingAdmin(admin.ModelAdmin):
    list_display = ['material', 'vendor', 'quantity', 'unit_price', 'total_amount', 'status', 'booking_date', 'booked_by']
    list_filter = ['status', 'booking_date', 'vendor', 'material']
    search_fields = ['material__name', 'vendor__name']
    date_hierarchy = 'booking_date'

@admin.register(ExpenseCategory)
class ExpenseCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'description']
    search_fields = ['name', 'description']

@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ['description', 'category', 'amount', 'expense_date', 'added_by']
    list_filter = ['category', 'expense_date', 'added_by']
    search_fields = ['description', 'receipt_number']
    date_hierarchy = 'expense_date'

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ['description', 'transaction_type', 'amount', 'transaction_date', 'created_by']
    list_filter = ['transaction_type', 'transaction_date', 'created_by']
    search_fields = ['description', 'reference_number']
    date_hierarchy = 'transaction_date'

@admin.register(PaymentPending)
class PaymentPendingAdmin(admin.ModelAdmin):
    list_display = ['description', 'payment_type', 'amount', 'due_date', 'is_paid', 'created_by']
    list_filter = ['payment_type', 'is_paid', 'due_date', 'created_by']
    search_fields = ['description', 'vendor_name']
    date_hierarchy = 'due_date'

@admin.register(UserTiming)
class UserTimingAdmin(admin.ModelAdmin):
    list_display = ['user', 'login_time', 'logout_time', 'session_duration', 'ip_address', 'date']
    list_filter = ['user', 'date']
    search_fields = ['user__username', 'ip_address']
    date_hierarchy = 'date'

@admin.register(EntryLog)
class EntryLogAdmin(admin.ModelAdmin):
    list_display = ['title', 'log_type', 'user', 'date']
    list_filter = ['log_type', 'user', 'date']
    search_fields = ['title', 'description']
    date_hierarchy = 'date'

@admin.register(CompanyDetails)
class CompanyDetailsAdmin(admin.ModelAdmin):
    list_display = ['company_name', 'gst_number', 'contact_number', 'email', 'updated_by', 'updated_at']
    search_fields = ['company_name', 'gst_number']
