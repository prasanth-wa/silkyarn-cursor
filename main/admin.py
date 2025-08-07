from django.contrib import admin
from .models import *

# Inventory Models
@admin.register(StockCategory)
class StockCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'description']
    search_fields = ['name']

@admin.register(Stock)
class StockAdmin(admin.ModelAdmin):
    list_display = ['product_name', 'category', 'quantity', 'unit', 'price_per_unit', 'total_value', 'date_added', 'added_by']
    list_filter = ['category', 'date_added', 'added_by']
    search_fields = ['product_name', 'remarks']
    readonly_fields = ['total_value']
    date_hierarchy = 'date_added'

# Track Models
@admin.register(Vendor)
class VendorAdmin(admin.ModelAdmin):
    list_display = ['name', 'contact_person', 'phone', 'email']
    search_fields = ['name', 'contact_person', 'phone', 'email']

@admin.register(MaterialType)
class MaterialTypeAdmin(admin.ModelAdmin):
    list_display = ['name', 'description']
    search_fields = ['name']

@admin.register(MaterialBooking)
class MaterialBookingAdmin(admin.ModelAdmin):
    list_display = ['material_type', 'vendor', 'quantity', 'unit', 'rate_per_unit', 'total_amount', 'status', 'booking_date', 'expected_delivery']
    list_filter = ['status', 'booking_date', 'expected_delivery', 'vendor', 'material_type']
    search_fields = ['material_type__name', 'vendor__name', 'remarks']
    readonly_fields = ['total_amount']
    date_hierarchy = 'booking_date'

# Expense Models
@admin.register(ExpenseCategory)
class ExpenseCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'description']
    search_fields = ['name']

@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ['description', 'category', 'amount', 'date', 'payment_method', 'added_by']
    list_filter = ['category', 'date', 'payment_method', 'added_by']
    search_fields = ['description', 'receipt_number']
    date_hierarchy = 'date'

# Accounts Models
@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ['description', 'transaction_type', 'amount', 'date', 'reference', 'created_by']
    list_filter = ['transaction_type', 'date', 'created_by']
    search_fields = ['description', 'reference']
    date_hierarchy = 'date'

@admin.register(PendingPayment)
class PendingPaymentAdmin(admin.ModelAdmin):
    list_display = ['description', 'payment_type', 'amount', 'due_date', 'priority', 'is_paid', 'vendor_name']
    list_filter = ['payment_type', 'priority', 'is_paid', 'due_date']
    search_fields = ['description', 'vendor_name']
    date_hierarchy = 'due_date'

# Management Models
@admin.register(UserSession)
class UserSessionAdmin(admin.ModelAdmin):
    list_display = ['user', 'login_time', 'logout_time', 'session_duration', 'ip_address']
    list_filter = ['login_time', 'user']
    search_fields = ['user__username', 'ip_address']
    readonly_fields = ['session_duration']
    date_hierarchy = 'login_time'

@admin.register(EntryLog)
class EntryLogAdmin(admin.ModelAdmin):
    list_display = ['title', 'created_by', 'created_at', 'is_important']
    list_filter = ['created_at', 'is_important', 'created_by']
    search_fields = ['title', 'content']
    date_hierarchy = 'created_at'

@admin.register(CompanyDetails)
class CompanyDetailsAdmin(admin.ModelAdmin):
    list_display = ['company_name', 'gst_number', 'city', 'state', 'phone', 'email', 'updated_at']
    search_fields = ['company_name', 'gst_number', 'city', 'state']
    readonly_fields = ['updated_at']

# Customize admin site header
admin.site.site_header = "Business Management System"
admin.site.site_title = "Business Management Admin"
admin.site.index_title = "Welcome to Business Management Administration"
