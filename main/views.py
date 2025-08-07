from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.http import HttpResponse, JsonResponse
from django.db.models import Sum, Q
from django.utils import timezone
from django.core.paginator import Paginator
from datetime import datetime, timedelta
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
import calendar
import json

from .models import *
from .forms import *

# Home and Authentication Views
def home(request):
    """Dashboard view with summary statistics"""
    if not request.user.is_authenticated:
        return redirect('login')
    
    context = {
        'total_stock_value': Stock.objects.aggregate(total=Sum('total_value'))['total'] or 0,
        'pending_bookings': MaterialBooking.objects.filter(status='pending').count(),
        'monthly_expenses': Expense.objects.filter(
            date__year=timezone.now().year, 
            date__month=timezone.now().month
        ).aggregate(total=Sum('amount'))['total'] or 0,
        'pending_payments': PendingPayment.objects.filter(is_paid=False).count(),
        'recent_stocks': Stock.objects.all()[:5],
        'recent_expenses': Expense.objects.all()[:5],
        'urgent_payments': PendingPayment.objects.filter(
            is_paid=False, 
            priority='urgent'
        )[:5],
    }
    return render(request, 'main/dashboard.html', context)

# Authentication Views
def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}!')
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})

# Inventory Views
@login_required
def add_stock(request):
    if request.method == 'POST':
        form = StockForm(request.POST)
        if form.is_valid():
            stock = form.save(commit=False)
            stock.added_by = request.user
            stock.save()
            messages.success(request, 'Stock added successfully!')
            return redirect('view_stock')
    else:
        form = StockForm()
    return render(request, 'main/inventory/add_stock.html', {'form': form})

@login_required
def view_stock(request):
    stocks = Stock.objects.all()
    
    # Filtering
    category = request.GET.get('category')
    date_from = request.GET.get('date_from')
    date_to = request.GET.get('date_to')
    
    if category:
        stocks = stocks.filter(category__name=category)
    if date_from:
        stocks = stocks.filter(date_added__gte=date_from)
    if date_to:
        stocks = stocks.filter(date_added__lte=date_to)
    
    # Pagination
    paginator = Paginator(stocks, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'categories': StockCategory.objects.all(),
        'filters': {
            'category': category,
            'date_from': date_from,
            'date_to': date_to,
        }
    }
    return render(request, 'main/inventory/view_stock.html', context)

@login_required
def monthly_stock(request):
    year = request.GET.get('year', timezone.now().year)
    month = request.GET.get('month', timezone.now().month)
    
    stocks = Stock.objects.filter(
        date_added__year=year,
        date_added__month=month
    )
    
    summary = stocks.values('category__name').annotate(
        total_quantity=Sum('quantity'),
        total_value=Sum('total_value')
    )
    
    context = {
        'stocks': stocks,
        'summary': summary,
        'year': int(year),
        'month': int(month),
        'month_name': calendar.month_name[int(month)],
        'years': range(2020, timezone.now().year + 2),
        'months': [(i, calendar.month_name[i]) for i in range(1, 13)],
    }
    return render(request, 'main/inventory/monthly_stock.html', context)

@login_required
def export_stock_pdf(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="stock_report.pdf"'
    
    doc = SimpleDocTemplate(response, pagesize=A4)
    elements = []
    styles = getSampleStyleSheet()
    
    # Title
    title = Paragraph("Stock Report", styles['Title'])
    elements.append(title)
    elements.append(Spacer(1, 12))
    
    # Table data
    data = [['Product Name', 'Category', 'Quantity', 'Price/Unit', 'Total Value', 'Date Added']]
    
    stocks = Stock.objects.all()
    for stock in stocks:
        data.append([
            stock.product_name,
            stock.category.get_name_display(),
            f"{stock.quantity} {stock.unit}",
            f"₹{stock.price_per_unit}",
            f"₹{stock.total_value}",
            stock.date_added.strftime('%Y-%m-%d')
        ])
    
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
    return response

# Track Views
@login_required
def booking_material(request):
    if request.method == 'POST':
        form = MaterialBookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.booked_by = request.user
            booking.save()
            messages.success(request, 'Material booking created successfully!')
            return redirect('track_material')
    else:
        form = MaterialBookingForm()
    return render(request, 'main/track/booking_material.html', {'form': form})

@login_required
def track_material(request):
    bookings = MaterialBooking.objects.all()
    
    # Filtering
    status = request.GET.get('status')
    vendor = request.GET.get('vendor')
    
    if status:
        bookings = bookings.filter(status=status)
    if vendor:
        bookings = bookings.filter(vendor_id=vendor)
    
    # Pagination
    paginator = Paginator(bookings, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'vendors': Vendor.objects.all(),
        'statuses': MaterialBooking.STATUS_CHOICES,
        'filters': {
            'status': status,
            'vendor': vendor,
        }
    }
    return render(request, 'main/track/track_material.html', context)

@login_required
def update_booking_status(request, booking_id):
    booking = get_object_or_404(MaterialBooking, id=booking_id)
    if request.method == 'POST':
        status = request.POST.get('status')
        if status in dict(MaterialBooking.STATUS_CHOICES):
            booking.status = status
            if status == 'received':
                booking.actual_delivery = timezone.now().date()
            booking.save()
            messages.success(request, 'Booking status updated successfully!')
    return redirect('track_material')

# Expense Views
@login_required
def add_expense(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            expense = form.save(commit=False)
            expense.added_by = request.user
            expense.save()
            messages.success(request, 'Expense added successfully!')
            return redirect('view_expenses')
    else:
        form = ExpenseForm()
    return render(request, 'main/expense/add_expense.html', {'form': form})

@login_required
def view_expenses(request):
    expenses = Expense.objects.all()
    
    # Filtering
    category = request.GET.get('category')
    month = request.GET.get('month')
    year = request.GET.get('year', timezone.now().year)
    
    if category:
        expenses = expenses.filter(category__name=category)
    if month:
        expenses = expenses.filter(date__month=month)
    if year:
        expenses = expenses.filter(date__year=year)
    
    # Summary
    total_expenses = expenses.aggregate(total=Sum('amount'))['total'] or 0
    category_summary = expenses.values('category__name').annotate(
        total=Sum('amount')
    ).order_by('-total')
    
    # Pagination
    paginator = Paginator(expenses, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'total_expenses': total_expenses,
        'category_summary': category_summary,
        'categories': ExpenseCategory.objects.all(),
        'months': [(i, calendar.month_name[i]) for i in range(1, 13)],
        'years': range(2020, timezone.now().year + 2),
        'filters': {
            'category': category,
            'month': month,
            'year': year,
        }
    }
    return render(request, 'main/expense/view_expenses.html', context)

@login_required
def export_expenses_pdf(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="expense_report.pdf"'
    
    doc = SimpleDocTemplate(response, pagesize=A4)
    elements = []
    styles = getSampleStyleSheet()
    
    # Title
    title = Paragraph("Expense Report", styles['Title'])
    elements.append(title)
    elements.append(Spacer(1, 12))
    
    # Table data
    data = [['Date', 'Category', 'Description', 'Amount', 'Payment Method']]
    
    expenses = Expense.objects.all()
    for expense in expenses:
        data.append([
            expense.date.strftime('%Y-%m-%d'),
            expense.category.get_name_display(),
            expense.description,
            f"₹{expense.amount}",
            expense.get_payment_method_display()
        ])
    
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
    return response

# Accounts Views
@login_required
def current_balance(request):
    total_income = Transaction.objects.filter(
        transaction_type='income'
    ).aggregate(total=Sum('amount'))['total'] or 0
    
    total_expenses = Transaction.objects.filter(
        transaction_type='expense'
    ).aggregate(total=Sum('amount'))['total'] or 0
    
    current_balance = total_income - total_expenses
    
    context = {
        'total_income': total_income,
        'total_expenses': total_expenses,
        'current_balance': current_balance,
        'recent_transactions': Transaction.objects.all()[:10],
    }
    return render(request, 'main/accounts/current_balance.html', context)

@login_required
def statement(request):
    transactions = Transaction.objects.all()
    
    # Filtering
    transaction_type = request.GET.get('type')
    date_from = request.GET.get('date_from')
    date_to = request.GET.get('date_to')
    
    if transaction_type:
        transactions = transactions.filter(transaction_type=transaction_type)
    if date_from:
        transactions = transactions.filter(date__gte=date_from)
    if date_to:
        transactions = transactions.filter(date__lte=date_to)
    
    # Pagination
    paginator = Paginator(transactions, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'filters': {
            'type': transaction_type,
            'date_from': date_from,
            'date_to': date_to,
        }
    }
    return render(request, 'main/accounts/statement.html', context)

@login_required
def payment_pending(request):
    payments = PendingPayment.objects.filter(is_paid=False)
    
    # Filtering
    priority = request.GET.get('priority')
    payment_type = request.GET.get('type')
    
    if priority:
        payments = payments.filter(priority=priority)
    if payment_type:
        payments = payments.filter(payment_type=payment_type)
    
    context = {
        'payments': payments,
        'priorities': PendingPayment._meta.get_field('priority').choices,
        'payment_types': PendingPayment.PAYMENT_TYPES,
        'filters': {
            'priority': priority,
            'type': payment_type,
        }
    }
    return render(request, 'main/accounts/payment_pending.html', context)

@login_required
def mark_payment_paid(request, payment_id):
    payment = get_object_or_404(PendingPayment, id=payment_id)
    payment.is_paid = True
    payment.paid_date = timezone.now().date()
    payment.save()
    messages.success(request, 'Payment marked as paid!')
    return redirect('payment_pending')

# Management Views
@login_required
def user_timing(request):
    sessions = UserSession.objects.all()
    
    # Filtering
    user_id = request.GET.get('user')
    date_from = request.GET.get('date_from')
    date_to = request.GET.get('date_to')
    
    if user_id:
        sessions = sessions.filter(user_id=user_id)
    if date_from:
        sessions = sessions.filter(login_time__date__gte=date_from)
    if date_to:
        sessions = sessions.filter(login_time__date__lte=date_to)
    
    # Pagination
    paginator = Paginator(sessions, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'users': User.objects.all(),
        'filters': {
            'user': user_id,
            'date_from': date_from,
            'date_to': date_to,
        }
    }
    return render(request, 'main/management/user_timing.html', context)

@login_required
def entry_log(request):
    if request.method == 'POST':
        form = EntryLogForm(request.POST)
        if form.is_valid():
            log = form.save(commit=False)
            log.created_by = request.user
            log.save()
            messages.success(request, 'Entry log created successfully!')
            return redirect('entry_log')
    else:
        form = EntryLogForm()
    
    logs = EntryLog.objects.all()
    
    # Pagination
    paginator = Paginator(logs, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'form': form,
        'page_obj': page_obj,
    }
    return render(request, 'main/management/entry_log.html', context)

@login_required
def company_details(request):
    try:
        company = CompanyDetails.objects.first()
    except CompanyDetails.DoesNotExist:
        company = None
    
    if request.method == 'POST':
        form = CompanyDetailsForm(request.POST, request.FILES, instance=company)
        if form.is_valid():
            company = form.save(commit=False)
            company.updated_by = request.user
            company.save()
            messages.success(request, 'Company details updated successfully!')
            return redirect('company_details')
    else:
        form = CompanyDetailsForm(instance=company)
    
    return render(request, 'main/management/company_details.html', {
        'form': form,
        'company': company
    })
