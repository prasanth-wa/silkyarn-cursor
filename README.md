# Business Management System

A comprehensive Django-based business management system designed for small to medium-sized businesses, particularly focused on silk and textile industries. This system provides complete management tools for inventory, material tracking, expenses, accounts, and general business operations.

## 🚀 Features

### 1. **Dashboard**
- Real-time business overview with key metrics
- Quick access buttons for common operations
- Recent activities and urgent notifications
- Interactive charts and statistics

### 2. **Inventory Management** 📦
- **Add Stock**: Add new inventory items with categories (Cocoon/Silk)
- **View Stock**: Browse all inventory with advanced filtering and search
- **Monthly Stock**: Generate monthly inventory reports
- **PDF Export**: Export stock reports as PDF documents

### 3. **Material Tracking** 🚚
- **Booking Material**: Create material booking requests
- **Track Material**: Monitor material status with color-coded indicators
- **Vendor Management**: Manage supplier information and contacts
- **Status Updates**: Track pending, confirmed, received, and cancelled orders

### 4. **Expense Management** 💰
- **Add Expenses**: Record expenses by category (Electricity, Water, Transport, Salary, etc.)
- **View Summary**: Analyze expenses with monthly/yearly breakdowns
- **Category Tracking**: Organize expenses by predefined categories
- **PDF Reports**: Generate detailed expense reports

### 5. **Accounts Module** 💳
- **Current Balance**: Auto-calculated balance from income and expenses
- **Statement**: Complete transaction history with filtering
- **Payment Pending**: Track unpaid bills and pending payments
- **Priority Management**: Set payment priorities (Low, Medium, High, Urgent)

### 6. **Management Tools** ⚙️
- **User Timing**: Track user login/logout sessions
- **Entry Log**: Maintain business notes and important logs
- **Company Details**: Manage company information and settings

### 7. **Authentication & Security** 🔐
- User login/logout system
- Role-based access control
- Session management
- Secure form handling with CSRF protection

## 🛠️ Technology Stack

- **Backend**: Django 5.2.5
- **Frontend**: Bootstrap 5.3, HTML5, CSS3, JavaScript
- **Database**: SQLite (easily configurable for PostgreSQL/MySQL)
- **PDF Generation**: ReportLab
- **Icons**: Font Awesome 6.0
- **Charts**: Chart.js (ready for integration)

## 📋 Requirements

- Python 3.8+
- Django 5.2.5
- ReportLab 4.4.3
- Pillow 11.3.0
- Additional dependencies in `requirements.txt`

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone <repository-url>
cd business_management
```

### 2. Set Up Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install django reportlab xhtml2pdf pillow
```

### 4. Database Setup
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser
```bash
python manage.py createsuperuser
```

### 6. Load Sample Data (Optional)
```bash
python populate_data.py
```

### 7. Run Development Server
```bash
python manage.py runserver
```

Visit `http://localhost:8000` to access the application.

## 📱 Default Login Credentials

After running the sample data script:
- **Username**: `admin`
- **Password**: `admin123`

## 🎯 Module Overview

### Inventory Module
- Categories: Cocoon, Silk
- Fields: Product name, quantity, unit, price, total value
- Features: Filtering by category and date range, PDF export

### Track Module
- Material types: Raw Cocoons, Silk Thread, Mulberry Leaves, Textile Dyes
- Status tracking: Pending → Confirmed → Received
- Vendor management with complete contact details

### Expense Module
- Categories: Electricity, Water, Transport, Salary, Maintenance, Office, Miscellaneous
- Payment methods: Cash, Bank Transfer, Card, Cheque
- Monthly and yearly expense analysis

### Accounts Module
- Income vs Expense tracking
- Automatic balance calculation
- Payment due date management
- Priority-based payment alerts

### Management Module
- User session tracking with IP and duration
- Important business logs and notes
- Company profile management

## 🔧 Configuration

### Settings Configuration
```python
# settings.py
TIME_ZONE = 'Asia/Kolkata'  # Adjust for your timezone
STATIC_URL = '/static/'
MEDIA_URL = '/media/'
LOGIN_URL = '/login/'
LOGIN_REDIRECT_URL = '/'
```

### Adding New Categories
```python
# For Stock Categories
StockCategory.objects.create(name='new_category')

# For Expense Categories  
ExpenseCategory.objects.create(name='new_expense_category')
```

## 📊 Sample Data

The system includes comprehensive sample data:
- 4 Stock items (2 Cocoon, 2 Silk products)
- 3 Vendors with complete contact information
- 4 Material types and 2 active bookings
- 4 Expense entries across different categories
- 3 Financial transactions
- 3 Pending payments with various priorities
- 3 Entry logs for business documentation
- Complete company profile setup

## 🖨️ PDF Generation

The system supports PDF export for:
- Stock inventory reports
- Expense summaries
- Financial statements
- Custom business reports

## 🔐 Security Features

- CSRF protection on all forms
- Login required decorators
- User session tracking
- Input validation and sanitization
- Secure file uploads

## 🎨 UI/UX Features

- Responsive Bootstrap design
- Professional color scheme
- Interactive dashboards
- Real-time calculations
- Mobile-friendly interface
- Print-ready reports

## 📈 Future Enhancements

- Advanced analytics and charts
- Multi-company support
- API integration
- Mobile app development
- Advanced reporting tools
- Automated notifications
- Inventory alerts and reorder points

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 📞 Support

For support and questions:
- Create an issue in the repository
- Contact the development team
- Check the documentation

## 🙏 Acknowledgments

- Django community for the excellent framework
- Bootstrap team for the responsive UI components
- ReportLab for PDF generation capabilities
- Font Awesome for the comprehensive icon set

---

**Business Management System** - Streamlining business operations with modern technology.