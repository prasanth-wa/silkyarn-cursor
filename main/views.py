from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponse, JsonResponse
from django.db.models import Sum, Q, Count
from django.utils import timezone
from datetime import datetime, timedelta
from decimal import Decimal
import calendar
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from io import BytesIO

from .models import (
    Category, Stock, Material, Vendor, MaterialBooking, 
    ExpenseCategory, Expense, Transaction, PaymentPending,
    UserTiming, EntryLog, CompanyDetails
)
from .forms import (
    StockForm, MaterialBookingForm, ExpenseForm, TransactionForm,
    PaymentPendingForm, EntryLogForm, CompanyDetailsForm
)

# Dashboard View
@login_required
def dashboard(request):
    # Get current month data
    today = timezone.now().date()
    current_month = today.month
    current_year = today.year
    
    # Inventory stats
    total_stock_items = Stock.objects.count()
    recent_stock = Stock.objects.filter(date_added__month=current_month, date_added__year=current_year).count()
    
    # Track stats
    pending_bookings = MaterialBooking.objects.filter(status='pending').count()
    received_this_month = MaterialBooking.objects.filter(status='received', actual_delivery__month=current_month, actual_delivery__year=current_year).count()
    
    # Expense stats
    total_expenses_this_month = Expense.objects.filter(expense_date__month=current_month, expense_date__year=current_year).aggregate(total=Sum('amount'))['total'] or 0
    
    # Account stats
    total_income = Transaction.objects.filter(transaction_type='income').aggregate(total=Sum('amount'))['total'] or 0
    total_expense_transactions = Transaction.objects.filter(transaction_type='expense').aggregate(total=Sum('amount'))['total'] or 0
    current_balance = total_income - total_expense_transactions
    pending_payments = PaymentPending.objects.filter(is_paid=False).count()
    
    context = {
        'total_stock_items': total_stock_items,
        'recent_stock': recent_stock,
        'pending_bookings': pending_bookings,
        'received_this_month': received_this_month,
        'total_expenses_this_month': total_expenses_this_month,
        'current_balance': current_balance,
        'pending_payments': pending_payments,
    }
    return render(request, 'main/dashboard.html', context)

# Inventory Module Views
@login_required
def add_stock(request):
    if request.method == 'POST':
        form = StockForm(request.POST)
        if form.is_valid():
            stock = form.save(commit=False)
            stock.added_by = request.user
            stock.save()
            messages.success(request, 'Stock added successfully!')
            return redirect('main:view_stock')
    else:
        form = StockForm()
    return render(request, 'main/inventory/add_stock.html', {'form': form})

@login_required
def view_stock(request):
    stocks = Stock.objects.all()
    category_filter = request.GET.get('category')
    date_from = request.GET.get('date_from')
    date_to = request.GET.get('date_to')
    
    if category_filter:
        stocks = stocks.filter(category__name=category_filter)
    if date_from:
        stocks = stocks.filter(date_added__gte=date_from)
    if date_to:
        stocks = stocks.filter(date_added__lte=date_to)
    
    categories = Category.objects.all()
    context = {
        'stocks': stocks,
        'categories': categories,
        'selected_category': category_filter,
        'date_from': date_from,
        'date_to': date_to,
    }
    return render(request, 'main/inventory/view_stock.html', context)

@login_required
def monthly_stock(request):
    year = request.GET.get('year', timezone.now().year)
    month = request.GET.get('month', timezone.now().month)
    
    try:
        year = int(year)
        month = int(month)
    except (ValueError, TypeError):
        year = timezone.now().year
        month = timezone.now().month
    
    stocks = Stock.objects.filter(date_added__year=year, date_added__month=month)
    
    # Group by category
    cocoon_stocks = stocks.filter(category__name='cocoon')
    silk_stocks = stocks.filter(category__name='silk')
    
    context = {
        'stocks': stocks,
        'cocoon_stocks': cocoon_stocks,
        'silk_stocks': silk_stocks,
        'year': year,
        'month': month,
        'month_name': calendar.month_name[month],
        'years': range(2020, timezone.now().year + 2),
        'months': [(i, calendar.month_name[i]) for i in range(1, 13)],
    }
    return render(request, 'main/inventory/monthly_stock.html', context)

@login_required
def export_inventory_pdf(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="inventory_report.pdf"'
    
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    elements = []
    styles = getSampleStyleSheet()
    
    # Title
    title = Paragraph("Inventory Report", styles['Title'])
    elements.append(title)
    elements.append(Spacer(1, 12))
    
    # Get data
    stocks = Stock.objects.all()
    
    # Create table data
    data = [['Product Name', 'Category', 'Quantity', 'Price', 'Date Added']]
    for stock in stocks:
        data.append([
            stock.product_name,
            stock.category.get_name_display(),
            str(stock.quantity),
            f"₹{stock.price}",
            stock.date_added.strftime('%Y-%m-%d')
        ])
    
    # Create table
    table = Table(data)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 14),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    
    elements.append(table)
    doc.build(elements)
    
    pdf = buffer.getvalue()
    buffer.close()
    response.write(pdf)
    return response

# Track Module Views
@login_required
def booking_material(request):
    if request.method == 'POST':
        form = MaterialBookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.booked_by = request.user
            booking.save()
            messages.success(request, 'Material booking created successfully!')
            return redirect('main:track_material')
    else:
        form = MaterialBookingForm()
    return render(request, 'main/track/booking_material.html', {'form': form})

@login_required
def track_material(request):
    bookings = MaterialBooking.objects.all()
    status_filter = request.GET.get('status')
    
    if status_filter:
        bookings = bookings.filter(status=status_filter)
    
    context = {
        'bookings': bookings,
        'selected_status': status_filter,
        'status_choices': MaterialBooking.STATUS_CHOICES,
    }
    return render(request, 'main/track/track_material.html', context)

# Expense Module Views
@login_required
def add_expenses(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            expense = form.save(commit=False)
            expense.added_by = request.user
            expense.save()
            messages.success(request, 'Expense added successfully!')
            return redirect('main:view_expenses')
    else:
        form = ExpenseForm()
    return render(request, 'main/expense/add_expenses.html', {'form': form})

@login_required
def view_expenses(request):
    expenses = Expense.objects.all()
    category_filter = request.GET.get('category')
    month_filter = request.GET.get('month')
    year_filter = request.GET.get('year')
    
    if category_filter:
        expenses = expenses.filter(category__name=category_filter)
    if month_filter:
        expenses = expenses.filter(expense_date__month=month_filter)
    if year_filter:
        expenses = expenses.filter(expense_date__year=year_filter)
    
    total_amount = expenses.aggregate(total=Sum('amount'))['total'] or 0
    
    context = {
        'expenses': expenses,
        'total_amount': total_amount,
        'categories': ExpenseCategory.objects.all(),
        'selected_category': category_filter,
        'selected_month': month_filter,
        'selected_year': year_filter,
        'months': [(i, calendar.month_name[i]) for i in range(1, 13)],
        'years': range(2020, timezone.now().year + 2),
    }
    return render(request, 'main/expense/view_expenses.html', context)

@login_required
def export_expense_pdf(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="expense_report.pdf"'
    
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    elements = []
    styles = getSampleStyleSheet()
    
    # Title
    title = Paragraph("Expense Report", styles['Title'])
    elements.append(title)
    elements.append(Spacer(1, 12))
    
    # Get data
    expenses = Expense.objects.all()
    
    # Create table data
    data = [['Description', 'Category', 'Amount', 'Date']]
    for expense in expenses:
        data.append([
            expense.description,
            expense.category.get_name_display(),
            f"₹{expense.amount}",
            expense.expense_date.strftime('%Y-%m-%d')
        ])
    
    # Create table
    table = Table(data)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 14),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    
    elements.append(table)
    doc.build(elements)
    
    pdf = buffer.getvalue()
    buffer.close()
    response.write(pdf)
    return response

# Accounts Module Views
@login_required
def current_balance(request):
    total_income = Transaction.objects.filter(transaction_type='income').aggregate(total=Sum('amount'))['total'] or 0
    total_expenses = Transaction.objects.filter(transaction_type='expense').aggregate(total=Sum('amount'))['total'] or 0
    current_balance = total_income - total_expenses
    
    recent_transactions = Transaction.objects.all()[:10]
    
    context = {
        'total_income': total_income,
        'total_expenses': total_expenses,
        'current_balance': current_balance,
        'recent_transactions': recent_transactions,
    }
    return render(request, 'main/accounts/current_balance.html', context)

@login_required
def statement(request):
    transactions = Transaction.objects.all()
    date_from = request.GET.get('date_from')
    date_to = request.GET.get('date_to')
    transaction_type = request.GET.get('type')
    
    if date_from:
        transactions = transactions.filter(transaction_date__gte=date_from)
    if date_to:
        transactions = transactions.filter(transaction_date__lte=date_to)
    if transaction_type:
        transactions = transactions.filter(transaction_type=transaction_type)
    
    context = {
        'transactions': transactions,
        'date_from': date_from,
        'date_to': date_to,
        'selected_type': transaction_type,
        'transaction_types': Transaction.TRANSACTION_TYPES,
    }
    return render(request, 'main/accounts/statement.html', context)

@login_required
def payment_pending(request):
    payments = PaymentPending.objects.filter(is_paid=False)
    
    context = {
        'payments': payments,
    }
    return render(request, 'main/accounts/payment_pending.html', context)

@login_required
def export_account_pdf(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="account_report.pdf"'
    
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    elements = []
    styles = getSampleStyleSheet()
    
    # Title
    title = Paragraph("Account Statement", styles['Title'])
    elements.append(title)
    elements.append(Spacer(1, 12))
    
    # Get data
    transactions = Transaction.objects.all()
    
    # Create table data
    data = [['Date', 'Description', 'Type', 'Amount']]
    for transaction in transactions:
        data.append([
            transaction.transaction_date.strftime('%Y-%m-%d'),
            transaction.description,
            transaction.get_transaction_type_display(),
            f"₹{transaction.amount}"
        ])
    
    # Create table
    table = Table(data)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 14),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    
    elements.append(table)
    doc.build(elements)
    
    pdf = buffer.getvalue()
    buffer.close()
    response.write(pdf)
    return response

# Management Module Views
@login_required
def user_timing(request):
    user_timings = UserTiming.objects.filter(user=request.user)
    
    context = {
        'user_timings': user_timings,
    }
    return render(request, 'main/management/user_timing.html', context)

@login_required
def entry_log(request):
    if request.method == 'POST':
        form = EntryLogForm(request.POST)
        if form.is_valid():
            log = form.save(commit=False)
            log.user = request.user
            log.save()
            messages.success(request, 'Log entry added successfully!')
            return redirect('main:entry_log')
    else:
        form = EntryLogForm()
    
    logs = EntryLog.objects.all()
    context = {
        'form': form,
        'logs': logs,
    }
    return render(request, 'main/management/entry_log.html', context)

@login_required
def company_details(request):
    try:
        company = CompanyDetails.objects.latest('updated_at')
    except CompanyDetails.DoesNotExist:
        company = None
    
    if request.method == 'POST':
        if company:
            form = CompanyDetailsForm(request.POST, request.FILES, instance=company)
        else:
            form = CompanyDetailsForm(request.POST, request.FILES)
        
        if form.is_valid():
            company_obj = form.save(commit=False)
            company_obj.updated_by = request.user
            company_obj.save()
            messages.success(request, 'Company details updated successfully!')
            return redirect('main:company_details')
    else:
        form = CompanyDetailsForm(instance=company)
    
    context = {
        'form': form,
        'company': company,
    }
    return render(request, 'main/management/company_details.html', context)
