from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

# Inventory Module Models
class StockCategory(models.Model):
    CATEGORY_CHOICES = [
        ('cocoon', 'Cocoon'),
        ('silk', 'Silk'),
    ]
    name = models.CharField(max_length=20, choices=CATEGORY_CHOICES, unique=True)
    description = models.TextField(blank=True)
    
    def __str__(self):
        return self.get_name_display()
    
    class Meta:
        verbose_name_plural = "Stock Categories"

class Stock(models.Model):
    product_name = models.CharField(max_length=200)
    category = models.ForeignKey(StockCategory, on_delete=models.CASCADE)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    unit = models.CharField(max_length=20, default='kg')
    price_per_unit = models.DecimalField(max_digits=10, decimal_places=2)
    total_value = models.DecimalField(max_digits=12, decimal_places=2, editable=False)
    date_added = models.DateTimeField(default=timezone.now)
    added_by = models.ForeignKey(User, on_delete=models.CASCADE)
    remarks = models.TextField(blank=True)
    
    def save(self, *args, **kwargs):
        self.total_value = self.quantity * self.price_per_unit
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.product_name} - {self.quantity} {self.unit}"
    
    class Meta:
        ordering = ['-date_added']

# Track Module Models
class Vendor(models.Model):
    name = models.CharField(max_length=200)
    contact_person = models.CharField(max_length=100, blank=True)
    phone = models.CharField(max_length=15, blank=True)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)
    
    def __str__(self):
        return self.name

class MaterialType(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    
    def __str__(self):
        return self.name

class MaterialBooking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('received', 'Received'),
        ('cancelled', 'Cancelled'),
    ]
    
    material_type = models.ForeignKey(MaterialType, on_delete=models.CASCADE)
    vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    unit = models.CharField(max_length=20, default='kg')
    rate_per_unit = models.DecimalField(max_digits=10, decimal_places=2)
    total_amount = models.DecimalField(max_digits=12, decimal_places=2, editable=False)
    booking_date = models.DateTimeField(default=timezone.now)
    expected_delivery = models.DateField()
    actual_delivery = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    booked_by = models.ForeignKey(User, on_delete=models.CASCADE)
    remarks = models.TextField(blank=True)
    
    def save(self, *args, **kwargs):
        self.total_amount = self.quantity * self.rate_per_unit
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.material_type.name} - {self.vendor.name} - {self.status}"
    
    class Meta:
        ordering = ['-booking_date']

# Expense Module Models
class ExpenseCategory(models.Model):
    CATEGORY_CHOICES = [
        ('electricity', 'Electricity'),
        ('water', 'Water'),
        ('transport', 'Transport'),
        ('salary', 'Salary'),
        ('maintenance', 'Maintenance'),
        ('office', 'Office Supplies'),
        ('miscellaneous', 'Miscellaneous'),
    ]
    name = models.CharField(max_length=20, choices=CATEGORY_CHOICES, unique=True)
    description = models.TextField(blank=True)
    
    def __str__(self):
        return self.get_name_display()
    
    class Meta:
        verbose_name_plural = "Expense Categories"

class Expense(models.Model):
    category = models.ForeignKey(ExpenseCategory, on_delete=models.CASCADE)
    description = models.CharField(max_length=200)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField(default=timezone.now)
    payment_method = models.CharField(max_length=50, choices=[
        ('cash', 'Cash'),
        ('bank', 'Bank Transfer'),
        ('card', 'Card'),
        ('cheque', 'Cheque'),
    ], default='cash')
    receipt_number = models.CharField(max_length=100, blank=True)
    added_by = models.ForeignKey(User, on_delete=models.CASCADE)
    remarks = models.TextField(blank=True)
    
    def __str__(self):
        return f"{self.category} - ₹{self.amount} - {self.date}"
    
    class Meta:
        ordering = ['-date']

# Accounts Module Models
class Transaction(models.Model):
    TRANSACTION_TYPES = [
        ('income', 'Income'),
        ('expense', 'Expense'),
    ]
    
    transaction_type = models.CharField(max_length=10, choices=TRANSACTION_TYPES)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    description = models.CharField(max_length=200)
    date = models.DateField(default=timezone.now)
    reference = models.CharField(max_length=100, blank=True)  # Invoice/Receipt number
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    
    def __str__(self):
        return f"{self.transaction_type} - ₹{self.amount} - {self.date}"
    
    class Meta:
        ordering = ['-date']

class PendingPayment(models.Model):
    PAYMENT_TYPES = [
        ('bill', 'Bill Payment'),
        ('salary', 'Salary'),
        ('vendor', 'Vendor Payment'),
        ('tax', 'Tax Payment'),
        ('loan', 'Loan Payment'),
    ]
    
    payment_type = models.CharField(max_length=20, choices=PAYMENT_TYPES)
    description = models.CharField(max_length=200)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    due_date = models.DateField()
    vendor_name = models.CharField(max_length=200, blank=True)
    priority = models.CharField(max_length=10, choices=[
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('urgent', 'Urgent'),
    ], default='medium')
    is_paid = models.BooleanField(default=False)
    paid_date = models.DateField(null=True, blank=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    
    def __str__(self):
        return f"{self.description} - ₹{self.amount} - Due: {self.due_date}"
    
    class Meta:
        ordering = ['due_date']

# Management Module Models
class UserSession(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    login_time = models.DateTimeField(default=timezone.now)
    logout_time = models.DateTimeField(null=True, blank=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    session_duration = models.DurationField(null=True, blank=True)
    
    def save(self, *args, **kwargs):
        if self.logout_time and self.login_time:
            self.session_duration = self.logout_time - self.login_time
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.user.username} - {self.login_time.strftime('%Y-%m-%d %H:%M')}"
    
    class Meta:
        ordering = ['-login_time']

class EntryLog(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(default=timezone.now)
    is_important = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.title} - {self.created_at.strftime('%Y-%m-%d')}"
    
    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = "Entry Logs"

class CompanyDetails(models.Model):
    company_name = models.CharField(max_length=200)
    gst_number = models.CharField(max_length=15, blank=True)
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    website = models.URLField(blank=True)
    logo = models.ImageField(upload_to='company/', blank=True)
    updated_by = models.ForeignKey(User, on_delete=models.CASCADE)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.company_name
    
    class Meta:
        verbose_name_plural = "Company Details"
