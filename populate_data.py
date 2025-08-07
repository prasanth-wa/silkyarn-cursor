#!/usr/bin/env python
import os
import sys
import django
from datetime import datetime, date, timedelta
from decimal import Decimal

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'business_management.settings')
django.setup()

from django.contrib.auth.models import User
from main.models import *

def populate_data():
    print("Populating database with sample data...")
    
    # Get or create admin user
    admin_user, created = User.objects.get_or_create(
        username='admin',
        defaults={
            'email': 'admin@example.com',
            'first_name': 'Admin',
            'last_name': 'User',
            'is_staff': True,
            'is_superuser': True
        }
    )
    if created:
        admin_user.set_password('admin123')
        admin_user.save()
    
    # Create Stock Categories
    cocoon_category, _ = StockCategory.objects.get_or_create(name='cocoon')
    silk_category, _ = StockCategory.objects.get_or_create(name='silk')
    
    # Create Sample Stock Data
    stock_data = [
        {
            'product_name': 'Premium Cocoon Grade A',
            'category': cocoon_category,
            'quantity': Decimal('150.50'),
            'unit': 'kg',
            'price_per_unit': Decimal('450.00'),
            'remarks': 'High quality cocoons from local farmers'
        },
        {
            'product_name': 'Standard Cocoon Grade B',
            'category': cocoon_category,
            'quantity': Decimal('200.00'),
            'unit': 'kg',
            'price_per_unit': Decimal('380.00'),
            'remarks': 'Standard quality cocoons'
        },
        {
            'product_name': 'Raw Silk Thread',
            'category': silk_category,
            'quantity': Decimal('75.25'),
            'unit': 'kg',
            'price_per_unit': Decimal('2800.00'),
            'remarks': 'Pure silk thread for weaving'
        },
        {
            'product_name': 'Mulberry Silk Fabric',
            'category': silk_category,
            'quantity': Decimal('50.00'),
            'unit': 'meters',
            'price_per_unit': Decimal('1200.00'),
            'remarks': 'Premium mulberry silk fabric'
        }
    ]
    
    for data in stock_data:
        Stock.objects.get_or_create(
            product_name=data['product_name'],
            defaults={**data, 'added_by': admin_user}
        )
    
    # Create Vendors
    vendors_data = [
        {
            'name': 'Karnataka Silk Suppliers',
            'contact_person': 'Rajesh Kumar',
            'phone': '+91-9876543210',
            'email': 'rajesh@karnataka-silk.com',
            'address': '123 Silk Road, Bangalore, Karnataka'
        },
        {
            'name': 'Tamil Nadu Cocoon Traders',
            'contact_person': 'Priya Sharma',
            'phone': '+91-9876543211',
            'email': 'priya@tn-cocoon.com',
            'address': '456 Cocoon Street, Chennai, Tamil Nadu'
        },
        {
            'name': 'Gujarat Textile Mills',
            'contact_person': 'Amit Patel',
            'phone': '+91-9876543212',
            'email': 'amit@gujarat-textile.com',
            'address': '789 Mill Road, Ahmedabad, Gujarat'
        }
    ]
    
    for vendor_data in vendors_data:
        Vendor.objects.get_or_create(
            name=vendor_data['name'],
            defaults=vendor_data
        )
    
    # Create Material Types
    material_types = [
        {'name': 'Raw Cocoons', 'description': 'Fresh cocoons from silkworm farming'},
        {'name': 'Silk Thread', 'description': 'Processed silk thread ready for weaving'},
        {'name': 'Mulberry Leaves', 'description': 'Fresh mulberry leaves for silkworm feeding'},
        {'name': 'Textile Dyes', 'description': 'Natural and synthetic dyes for silk coloring'}
    ]
    
    for material_data in material_types:
        MaterialType.objects.get_or_create(
            name=material_data['name'],
            defaults=material_data
        )
    
    # Create Material Bookings
    vendors = list(Vendor.objects.all())
    material_types_objs = list(MaterialType.objects.all())
    
    if vendors and material_types_objs:
        booking_data = [
            {
                'material_type': material_types_objs[0],
                'vendor': vendors[0],
                'quantity': Decimal('500.00'),
                'unit': 'kg',
                'rate_per_unit': Decimal('420.00'),
                'expected_delivery': date.today() + timedelta(days=7),
                'status': 'confirmed',
                'remarks': 'Urgent requirement for upcoming production'
            },
            {
                'material_type': material_types_objs[1],
                'vendor': vendors[1],
                'quantity': Decimal('100.00'),
                'unit': 'kg',
                'rate_per_unit': Decimal('2500.00'),
                'expected_delivery': date.today() + timedelta(days=14),
                'status': 'pending',
                'remarks': 'High quality silk thread order'
            }
        ]
        
        for booking in booking_data:
            MaterialBooking.objects.get_or_create(
                material_type=booking['material_type'],
                vendor=booking['vendor'],
                quantity=booking['quantity'],
                defaults={**booking, 'booked_by': admin_user}
            )
    
    # Create Expense Categories
    expense_categories = [
        'electricity', 'water', 'transport', 'salary', 
        'maintenance', 'office', 'miscellaneous'
    ]
    
    for category in expense_categories:
        ExpenseCategory.objects.get_or_create(name=category)
    
    # Create Sample Expenses
    expense_cats = list(ExpenseCategory.objects.all())
    
    if expense_cats:
        expenses_data = [
            {
                'category': expense_cats[0],  # electricity
                'description': 'Monthly Electricity Bill',
                'amount': Decimal('15000.00'),
                'date': date.today() - timedelta(days=5),
                'payment_method': 'bank',
                'receipt_number': 'ELEC001'
            },
            {
                'category': expense_cats[2],  # transport
                'description': 'Vehicle Fuel Expense',
                'amount': Decimal('8500.00'),
                'date': date.today() - timedelta(days=3),
                'payment_method': 'cash',
                'receipt_number': 'FUEL001'
            },
            {
                'category': expense_cats[3],  # salary
                'description': 'Staff Salary - March 2024',
                'amount': Decimal('45000.00'),
                'date': date.today() - timedelta(days=1),
                'payment_method': 'bank',
                'receipt_number': 'SAL001'
            },
            {
                'category': expense_cats[5],  # office
                'description': 'Office Supplies Purchase',
                'amount': Decimal('3200.00'),
                'date': date.today() - timedelta(days=7),
                'payment_method': 'card',
                'receipt_number': 'OFF001'
            }
        ]
        
        for expense_data in expenses_data:
            Expense.objects.get_or_create(
                description=expense_data['description'],
                defaults={**expense_data, 'added_by': admin_user}
            )
    
    # Create Sample Transactions
    transactions_data = [
        {
            'transaction_type': 'income',
            'amount': Decimal('150000.00'),
            'description': 'Silk Product Sales - March 2024',
            'date': date.today() - timedelta(days=2),
            'reference': 'INV001'
        },
        {
            'transaction_type': 'income',
            'amount': Decimal('85000.00'),
            'description': 'Cocoon Sales to Local Traders',
            'date': date.today() - timedelta(days=5),
            'reference': 'INV002'
        },
        {
            'transaction_type': 'expense',
            'amount': Decimal('45000.00'),
            'description': 'Staff Salary Payment',
            'date': date.today() - timedelta(days=1),
            'reference': 'EXP001'
        }
    ]
    
    for transaction_data in transactions_data:
        Transaction.objects.get_or_create(
            description=transaction_data['description'],
            defaults={**transaction_data, 'created_by': admin_user}
        )
    
    # Create Pending Payments
    pending_payments_data = [
        {
            'payment_type': 'bill',
            'description': 'Monthly Internet Bill',
            'amount': Decimal('2500.00'),
            'due_date': date.today() + timedelta(days=5),
            'vendor_name': 'Airtel Business',
            'priority': 'medium'
        },
        {
            'payment_type': 'vendor',
            'description': 'Payment to Karnataka Silk Suppliers',
            'amount': Decimal('210000.00'),
            'due_date': date.today() + timedelta(days=3),
            'vendor_name': 'Karnataka Silk Suppliers',
            'priority': 'high'
        },
        {
            'payment_type': 'tax',
            'description': 'GST Payment - Q1 2024',
            'amount': Decimal('25000.00'),
            'due_date': date.today() + timedelta(days=1),
            'vendor_name': 'Income Tax Department',
            'priority': 'urgent'
        }
    ]
    
    for payment_data in pending_payments_data:
        PendingPayment.objects.get_or_create(
            description=payment_data['description'],
            defaults={**payment_data, 'created_by': admin_user}
        )
    
    # Create Entry Logs
    entry_logs_data = [
        {
            'title': 'Production Planning Meeting',
            'content': 'Discussed the upcoming production schedule for April 2024. Decided to increase cocoon procurement by 20% to meet growing demand.',
            'is_important': True
        },
        {
            'title': 'Quality Control Check',
            'content': 'Completed quality inspection of latest silk batch. All products meet our quality standards. Ready for packaging and dispatch.',
            'is_important': False
        },
        {
            'title': 'Vendor Agreement Review',
            'content': 'Reviewed contract terms with major suppliers. Negotiated better rates for bulk purchases. New agreements effective from next month.',
            'is_important': True
        }
    ]
    
    for log_data in entry_logs_data:
        EntryLog.objects.get_or_create(
            title=log_data['title'],
            defaults={**log_data, 'created_by': admin_user}
        )
    
    # Create Company Details
    company_data = {
        'company_name': 'Premium Silk Industries Pvt. Ltd.',
        'gst_number': '29ABCDE1234F1Z5',
        'address': '123 Silk Production Complex, Industrial Area',
        'city': 'Bangalore',
        'state': 'Karnataka',
        'pincode': '560001',
        'phone': '+91-80-12345678',
        'email': 'info@premiumsilk.com',
        'website': 'https://www.premiumsilk.com'
    }
    
    CompanyDetails.objects.get_or_create(
        company_name=company_data['company_name'],
        defaults={**company_data, 'updated_by': admin_user}
    )
    
    print("✅ Sample data populated successfully!")
    print("\nYou can now login with:")
    print("Username: admin")
    print("Password: admin123")
    print("\nThe application includes:")
    print("📦 4 Stock items (2 Cocoon, 2 Silk)")
    print("🚚 2 Material bookings")
    print("💰 4 Expense entries")
    print("💳 3 Transaction records")
    print("⏰ 3 Pending payments")
    print("📝 3 Entry logs")
    print("🏢 Company details")

if __name__ == '__main__':
    populate_data()