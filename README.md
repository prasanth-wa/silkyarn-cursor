# Business Management System

A comprehensive Django-based business management system for tracking inventory, materials, expenses, and accounts with PDF export capabilities.

## Features

### 🏭 Inventory Module
- **Add Stock**: Add new inventory items with categories (Cocoon/Silk)
- **View Stock**: Browse inventory with filtering by category and date
- **Monthly Stock**: View monthly inventory summaries
- **PDF Export**: Generate and download inventory reports

### 🚛 Track Module
- **Booking Material**: Book materials from vendors
- **Track Material**: Monitor material delivery status with color-coded indicators
- **Vendor Management**: Manage vendor information and contacts

### 💰 Expense Module
- **Add Expenses**: Record various expenses (Electricity, Water, Transport, Salary, etc.)
- **View Summary**: View expenses with filtering and categorization
- **PDF Export**: Generate expense reports

### 🏦 Accounts Module
- **Current Balance**: View real-time financial balance
- **Statement**: Generate financial statements with transaction history
- **Payment Pending**: Track unpaid bills and pending payments
- **PDF Export**: Download financial reports

### ⚙️ Management Module
- **User Timing**: Track user login/logout times and session duration
- **Entry Log**: Manual logging system for notes and records
- **Company Details**: Manage company information, GST, and contact details

## Technology Stack

- **Backend**: Django 5.2.5
- **Database**: SQLite (development) / PostgreSQL (production ready)
- **Frontend**: Bootstrap 5.3.0 with custom CSS
- **PDF Generation**: ReportLab
- **Icons**: Bootstrap Icons

## Installation & Setup

### Prerequisites
- Python 3.8+
- pip
- Virtual environment (recommended)

### Quick Start

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd business-management-system
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**
   ```bash
   python manage.py migrate
   ```

5. **Create superuser**
   ```bash
   python manage.py createsuperuser
   ```

6. **Start development server**
   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   - Main application: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

### Demo Credentials
- **Username**: admin
- **Password**: admin123

## Project Structure

```
business_management/
├── main/                       # Main Django app
│   ├── models.py              # Database models
│   ├── views.py               # View functions
│   ├── forms.py               # Django forms
│   ├── admin.py               # Admin interface
│   └── urls.py                # URL patterns
├── business_management/       # Project settings
│   ├── settings.py            # Django settings
│   └── urls.py                # Main URL configuration
├── templates/                 # HTML templates
│   ├── base.html             # Base template with navbar
│   └── main/                 # App-specific templates
├── static/                    # Static files (CSS, JS, images)
├── media/                     # User uploaded files
├── requirements.txt           # Python dependencies
└── manage.py                  # Django management script
```

## Usage Guide

### Dashboard
The dashboard provides a comprehensive overview of your business:
- Stock statistics and recent additions
- Pending material bookings
- Monthly expense totals
- Current account balance
- Quick action buttons for common tasks

### Adding Inventory
1. Navigate to **Inventory > Add Stock**
2. Fill in product details:
   - Product name
   - Category (Cocoon or Silk)
   - Quantity
   - Price per unit
   - Date added
3. Click "Add Stock" to save

### Tracking Materials
1. Go to **Track > Booking Material**
2. Select material and vendor
3. Enter quantity and pricing
4. Set expected delivery date
5. Track status in **Track > Track Material**

### Managing Expenses
1. Visit **Expense > Add Expenses**
2. Select expense category
3. Enter description and amount
4. Add receipt number and notes
5. View summaries with filtering options

### Financial Management
- Monitor current balance in **Accounts > Current Balance**
- Generate statements with date filtering
- Track pending payments and due dates
- Export comprehensive financial reports

## PDF Export Features

All modules support PDF export functionality:
- **Inventory Reports**: Complete stock listings with values
- **Expense Reports**: Categorized expense summaries
- **Financial Statements**: Transaction history and balances
- **Custom Formatting**: Professional layouts with company branding

## Admin Interface

Access the Django admin at `/admin/` to:
- Manage all data models directly
- View detailed records with filtering
- Bulk operations and data management
- User and permission management

## Development

### Adding New Features
1. Create models in `main/models.py`
2. Add forms in `main/forms.py`
3. Implement views in `main/views.py`
4. Create templates in `templates/main/`
5. Update URL patterns in `main/urls.py`

### Database Changes
```bash
python manage.py makemigrations
python manage.py migrate
```

### Customization
- Modify `static/css/custom.css` for styling changes
- Update `templates/base.html` for navigation changes
- Configure `settings.py` for environment-specific settings

## Production Deployment

For production deployment:

1. **Environment Variables**
   ```bash
   export DEBUG=False
   export SECRET_KEY='your-secret-key'
   export DATABASE_URL='postgresql://user:pass@localhost/dbname'
   ```

2. **Static Files**
   ```bash
   python manage.py collectstatic
   ```

3. **Database Setup**
   - Use PostgreSQL for production
   - Configure proper backup strategies

4. **Security**
   - Set proper `ALLOWED_HOSTS`
   - Use HTTPS in production
   - Configure secure cookie settings

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For issues and questions:
- Create an issue in the repository
- Check the documentation
- Review the Django official documentation

## Changelog

### Version 1.0.0
- Initial release
- Complete inventory management
- Material tracking system
- Expense management
- Account management
- PDF export functionality
- Responsive Bootstrap UI
- Admin interface integration