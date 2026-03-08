"""
Quick API Reference for Vendor Management System Backend
"""

API_ENDPOINTS = {
    # Vendor Endpoints
    "GET /api/vendors": {
        "params": {"productId": "string (required)"},
        "description": "Get all vendors for a specific product",
        "example": "GET /api/vendors?productId=PROD001"
    },
    "GET /api/vendors/<vendor_id>": {
        "params": {"vendor_id": "integer (URL parameter)"},
        "description": "Get a specific vendor by ID",
        "example": "GET /api/vendors/1"
    },
    "POST /api/vendors": {
        "body": {
            "name": "string (required)",
            "email": "string (optional)",
            "phone": "string (optional)",
            "location": "string (optional)",
            "status": "string (optional, default: Active)",
            "ship_code": "string (required)",
            "ship_name": "string (optional)",
            "vendor_code": "string (required)",
            "region_code": "string (optional)"
        },
        "description": "Create a new vendor"
    },
    "PUT /api/vendors/<vendor_id>": {
        "body": {
            "name": "string (optional)",
            "email": "string (optional)",
            "phone": "string (optional)",
            "location": "string (optional)",
            "status": "string (optional)",
            "ship_code": "string (optional)",
            "ship_name": "string (optional)",
            "vendor_code": "string (optional)",
            "region_code": "string (optional)"
        },
        "description": "Update an existing vendor"
    },
    "DELETE /api/vendors/<vendor_id>": {
        "description": "Delete a vendor"
    },
    
    # Ship Code Endpoints
    "GET /api/ship-codes": {
        "description": "Get all ship codes"
    },
    "POST /api/ship-codes": {
        "body": {
            "code": "string (required, unique)",
            "ship_name": "string (required)"
        },
        "description": "Create a new ship code"
    },
    "GET /api/ship-codes/<ship_code_id>": {
        "description": "Get a specific ship code"
    },
    
    # Vendor Code Endpoints
    "GET /api/vendor-codes": {
        "params": {"shipCode": "string (required)"},
        "description": "Get vendor codes for a specific ship code",
        "example": "GET /api/vendor-codes?shipCode=SHIP001"
    },
    "POST /api/vendor-codes": {
        "body": {
            "code": "string (required)",
            "ship_code_id": "integer (required, foreign key)",
            "description": "string (optional)"
        },
        "description": "Create a new vendor code"
    },
    
    # Product Endpoints
    "GET /api/products": {
        "description": "Get all products"
    },
    "POST /api/products": {
        "body": {
            "id": "string (required, unique)",
            "name": "string (required)",
            "description": "string (optional)"
        },
        "description": "Create a new product"
    },
    "POST /api/products/<product_id>/vendors": {
        "body": {
            "vendor_id": "integer (required)"
        },
        "description": "Add a vendor to a product"
    },
    
    # Comment Endpoints
    "GET /api/comments": {
        "params": {
            "vendorId": "integer (required)",
            "productId": "string (required)"
        },
        "description": "Get comments for a vendor-product combination",
        "example": "GET /api/comments?vendorId=1&productId=PROD001"
    },
    "POST /api/comments": {
        "body": {
            "vendorId": "integer (required)",
            "productId": "string (required)",
            "text": "string (required)",
            "created_by": "string (optional, default: Anonymous)",
            "timestamp": "ISO datetime string (optional, default: current time)"
        },
        "description": "Add a comment"
    },
    "DELETE /api/comments/<comment_id>": {
        "description": "Delete a comment"
    },
    
    # Health Check
    "GET /api/health": {
        "description": "Check if API is running"
    }
}

# HTTP Status Codes
STATUS_CODES = {
    200: "OK - Request successful",
    201: "Created - Resource created successfully",
    400: "Bad Request - Invalid request data",
    404: "Not Found - Resource not found",
    500: "Internal Server Error"
}

# Common Data Structures
VENDOR_RESPONSE = {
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

SHIP_CODE_RESPONSE = {
    "id": 1,
    "code": "SHIP001",
    "ship_name": "Shanghai Port",
    "created_at": "2024-01-15T10:30:00"
}

COMMENT_RESPONSE = {
    "id": 1,
    "vendor_id": 1,
    "product_id": "PROD001",
    "text": "Great vendor!",
    "created_by": "John Doe",
    "timestamp": "2024-01-20T14:45:00"
}

PRODUCT_RESPONSE = {
    "id": "PROD001",
    "name": "Electronics Component A",
    "description": "High-quality electronic component",
    "created_at": "2024-01-15T10:30:00",
    "updated_at": "2024-01-15T10:30:00"
}

# Error Response Template
ERROR_RESPONSE = {
    "error": "Error message here"
}

# Usage Examples
USAGE_EXAMPLES = """
cURL EXAMPLES:

1. Get vendors for a product:
   curl "http://localhost:5000/api/vendors?productId=PROD001"

2. Get all ship codes:
   curl "http://localhost:5000/api/ship-codes"

3. Get vendor codes for a ship:
   curl "http://localhost:5000/api/vendor-codes?shipCode=SHIP001"

4. Get comments for vendor-product:
   curl "http://localhost:5000/api/comments?vendorId=1&productId=PROD001"

5. Add a comment:
   curl -X POST http://localhost:5000/api/comments \\
        -H "Content-Type: application/json" \\
        -d '{
          "vendorId": 1,
          "productId": "PROD001",
          "text": "Great vendor!",
          "created_by": "John Doe"
        }'

6. Create a new vendor:
   curl -X POST http://localhost:5000/api/vendors \\
        -H "Content-Type: application/json" \\
        -d '{
          "name": "New Vendor Inc.",
          "email": "contact@newvendor.com",
          "ship_code": "SHIP001",
          "vendor_code": "VEND001"
        }'

7. Create a ship code:
   curl -X POST http://localhost:5000/api/ship-codes \\
        -H "Content-Type: application/json" \\
        -d '{
          "code": "SHIP004",
          "ship_name": "Hong Kong Port"
        }'

8. Create a product:
   curl -X POST http://localhost:5000/api/products \\
        -H "Content-Type: application/json" \\
        -d '{
          "id": "PROD004",
          "name": "New Product",
          "description": "Product description"
        }'

9. Add vendor to product:
   curl -X POST http://localhost:5000/api/products/PROD001/vendors \\
        -H "Content-Type: application/json" \\
        -d '{"vendor_id": 1}'

10. Update vendor:
    curl -X PUT http://localhost:5000/api/vendors/1 \\
         -H "Content-Type: application/json" \\
         -d '{"status": "Inactive"}'

11. Delete vendor:
    curl -X DELETE http://localhost:5000/api/vendors/1

12. Delete comment:
    curl -X DELETE http://localhost:5000/api/comments/1

13. Health check:
    curl http://localhost:5000/api/health
"""

if __name__ == "__main__":
    print("API Reference for Vendor Management System")
    print("=" * 50)
    print(USAGE_EXAMPLES)
