# Vendor Management System Backend

Flask backend for the Vendor Management System with MySQL database integration.

## Project Structure

```
Vendor_Management_System_Backend/
├── app.py                 # Flask application factory
├── config.py             # Configuration management
├── models.py             # SQLAlchemy database models
├── init_db.py           # Sample data initialization script
├── requirements.txt      # Python dependencies
├── .env                 # Environment variables
└── api/
    ├── __init__.py
    ├── routes.py        # API endpoints
    └── error_handlers.py # Error handling
```

## Prerequisites

- Python 3.8 or higher
- MySQL Server 5.7 or higher
- pip (Python package manager)

## Setup Instructions

### 1. Create MySQL Database

Open MySQL command line or MySQL Workbench and run:

```sql
CREATE DATABASE vendor_management_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 2. Install Python Dependencies

```bash
cd Vendor_Management_System_Backend
pip install -r requirements.txt
```

### 3. Configure Environment

Edit `.env` file with your MySQL credentials:

```env
# Database Configuration
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=vendor_management_db

# Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=your_secret_key_here
```

### 4. Initialize Database with Sample Data

```bash
python init_db.py
```

This will create all tables and populate them with sample data.

### 5. Run the Flask Application

```bash
python app.py
```

The server will start at `http://localhost:5000`

## API Endpoints

### Vendors

- `GET /api/vendors?productId={productId}` - Get vendors for a product
- `GET /api/vendors/{vendorId}` - Get vendor by ID
- `POST /api/vendors` - Create new vendor
- `PUT /api/vendors/{vendorId}` - Update vendor
- `DELETE /api/vendors/{vendorId}` - Delete vendor

### Ship Codes

- `GET /api/ship-codes` - Get all ship codes
- `POST /api/ship-codes` - Create new ship code
- `GET /api/ship-codes/{shipCodeId}` - Get ship code by ID

### Vendor Codes

- `GET /api/vendor-codes?shipCode={shipCode}` - Get vendor codes for a ship code
- `POST /api/vendor-codes` - Create new vendor code

### Products

- `GET /api/products` - Get all products
- `POST /api/products` - Create new product
- `POST /api/products/{productId}/vendors` - Add vendor to product

### Comments

- `GET /api/comments?vendorId={vendorId}&productId={productId}` - Get comments
- `POST /api/comments` - Add new comment
- `DELETE /api/comments/{commentId}` - Delete comment

### Health Check

- `GET /api/health` - Health check

## Database Models

### Product
- `id` (String, Primary Key)
- `name` (String, Required)
- `description` (Text)
- `created_at` (DateTime)
- `updated_at` (DateTime)

### Vendor
- `id` (Integer, Primary Key, Auto-increment)
- `name` (String, Required)
- `email` (String)
- `phone` (String)
- `location` (String)
- `status` (String) - Active/Inactive/Suspended
- `ship_code` (String, Required)
- `ship_name` (String)
- `vendor_code` (String, Required)
- `region_code` (String)
- `created_at` (DateTime)
- `updated_at` (DateTime)

### ShipCode
- `id` (Integer, Primary Key, Auto-increment)
- `code` (String, Unique, Required)
- `ship_name` (String, Required)
- `created_at` (DateTime)

### VendorCode
- `id` (Integer, Primary Key, Auto-increment)
- `code` (String, Required)
- `ship_code_id` (Integer, Foreign Key)
- `description` (Text)
- `created_at` (DateTime)
- Unique constraint on (code, ship_code_id)

### Comment
- `id` (Integer, Primary Key, Auto-increment)
- `vendor_id` (Integer, Foreign Key)
- `product_id` (String, Foreign Key)
- `text` (Text, Required)
- `created_by` (String)
- `timestamp` (DateTime)

## Request/Response Examples

### Get Vendors by Product ID

**Request:**
```
GET /api/vendors?productId=PROD001
```

**Response:**
```json
[
  {
    "id": 1,
    "name": "Global Supplies Inc.",
    "email": "contact@globalsupplies.com",
    "phone": "+1-555-0101",
    "location": "New York, USA",
    "status": "Active",
    "shipCode": "SHIP001",
    "shipName": "Shanghai Port",
    "vendorCode": "VEND001",
    "regionCode": "NA",
    "created_at": "2024-01-15T10:30:00",
    "updated_at": "2024-01-15T10:30:00"
  }
]
```

### Add Comment

**Request:**
```
POST /api/comments
Content-Type: application/json

{
  "vendorId": 1,
  "productId": "PROD001",
  "text": "Great quality and fast delivery",
  "created_by": "John Doe",
  "timestamp": "2024-01-20T14:45:00"
}
```

**Response:**
```json
{
  "message": "Comment added successfully",
  "comment": {
    "id": 6,
    "vendor_id": 1,
    "product_id": "PROD001",
    "text": "Great quality and fast delivery",
    "created_by": "John Doe",
    "timestamp": "2024-01-20T14:45:00"
  }
}
```

### Get Ship Codes

**Request:**
```
GET /api/ship-codes
```

**Response:**
```json
[
  {
    "id": 1,
    "code": "SHIP001",
    "ship_name": "Shanghai Port",
    "created_at": "2024-01-15T10:30:00"
  },
  {
    "id": 2,
    "code": "SHIP002",
    "ship_name": "Singapore Port",
    "created_at": "2024-01-15T10:30:00"
  }
]
```

### Get Vendor Codes by Ship Code

**Request:**
```
GET /api/vendor-codes?shipCode=SHIP001
```

**Response:**
```json
{
  "vendorCodes": ["VEND001", "VEND002"]
}
```

## Features

✓ Complete CRUD operations for all entities
✓ Proper error handling and validation
✓ CORS enabled for frontend integration
✓ Database indexing for performance
✓ Foreign key relationships
✓ Timestamp tracking (created_at, updated_at)
✓ Environment-based configuration
✓ Sample data initialization script
✓ RESTful API design

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `FLASK_ENV` | development | Environment (development/production/testing) |
| `FLASK_DEBUG` | True | Debug mode |
| `SECRET_KEY` | dev-secret-key | Flask secret key for sessions |
| `DB_HOST` | localhost | MySQL host |
| `DB_PORT` | 3306 | MySQL port |
| `DB_USER` | root | MySQL username |
| `DB_PASSWORD` | - | MySQL password |
| `DB_NAME` | vendor_management_db | Database name |
| `SERVER_PORT` | 5000 | Flask server port |
| `SERVER_HOST` | 0.0.0.0 | Flask server host |

## Troubleshooting

### Database Connection Error
- Ensure MySQL server is running
- Verify credentials in `.env` file
- Check if database `vendor_management_db` exists

### Module Import Error
- Make sure all dependencies are installed: `pip install -r requirements.txt`
- Verify Python version is 3.8 or higher

### CORS Issues
- Frontend URL should be in the `CORS_RESOURCES` configuration
- Update `config.py` if using different frontend URL

## Frontend Integration

The frontend expects the API to be available at `http://localhost:5000/api`

Update the frontend `.env` file:
```env
VITE_API_URL=http://localhost:5000/api
```

## Production Deployment

For production deployment:

1. Update `.env` with production credentials
2. Set `FLASK_ENV=production`
3. Set `FLASK_DEBUG=False`
4. Use a production WSGI server like Gunicorn:
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 app:create_app()
   ```
5. Set up proper logging and monitoring
6. Use environment-based configuration for sensitive data

## License

This project is part of the Vendor Management System.

## Support

For issues or questions, contact the development team.
