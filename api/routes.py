# from flask import Blueprint, request, jsonify
# from datetime import datetime
# from models import db, Vendor, Product, ShipCode, VendorCode, Comment, product_vendor

# api_bp = Blueprint('api', __name__)

# # ==================== VENDOR ENDPOINTS ====================

# @api_bp.route('/vendors', methods=['GET'])
# def get_vendors_by_product():
#     """
#     Get vendors for a specific product ID
#     Query params: productId
#     """
#     product_id = request.args.get('productId')
    
#     if not product_id:
#         return jsonify({'error': 'Product ID is required'}), 400
    
#     try:
#         # Get product
#         product = Product.query.get(product_id)
        
#         if not product:
#             return jsonify({
#                 'error': 'Product not found',
#                 'productId': product_id
#             }), 404
        
#         # Get all vendors associated with this product
#         vendors = Vendor.query.join(
#             product_vendor,
#             product_vendor.c.vendor_id == Vendor.id
#         ).filter(
#             product_vendor.c.product_id == product_id
#         ).all()
        
#         return jsonify([vendor.to_dict() for vendor in vendors]), 200
    
#     except Exception as e:
#         return jsonify({'error': str(e)}), 500


# @api_bp.route('/vendors/<int:vendor_id>', methods=['GET'])
# def get_vendor_by_id(vendor_id):
#     """Get a specific vendor by ID"""
#     try:
#         vendor = Vendor.query.get(vendor_id)
        
#         if not vendor:
#             return jsonify({'error': 'Vendor not found'}), 404
        
#         return jsonify(vendor.to_dict()), 200
    
#     except Exception as e:
#         return jsonify({'error': str(e)}), 500


# @api_bp.route('/vendors', methods=['POST'])
# def create_vendor():
#     """Create a new vendor"""
#     try:
#         data = request.get_json()
        
#         # Validate required fields
#         required_fields = ['name', 'ship_code', 'vendor_code']
#         if not all(field in data for field in required_fields):
#             return jsonify({'error': 'Missing required fields'}), 400
        
#         # Create vendor
#         vendor = Vendor(
#             name=data.get('name'),
#             email=data.get('email'),
#             phone=data.get('phone'),
#             location=data.get('location'),
#             status=data.get('status', 'Active'),
#             ship_code=data.get('ship_code'),
#             ship_name=data.get('ship_name'),
#             vendor_code=data.get('vendor_code'),
#             region_code=data.get('region_code')
#         )
        
#         db.session.add(vendor)
#         db.session.commit()
        
#         return jsonify({
#             'message': 'Vendor created successfully',
#             'vendor': vendor.to_dict()
#         }), 201
    
#     except Exception as e:
#         db.session.rollback()
#         return jsonify({'error': str(e)}), 500


# @api_bp.route('/vendors/<int:vendor_id>', methods=['PUT'])
# def update_vendor(vendor_id):
#     """Update a vendor"""
#     try:
#         vendor = Vendor.query.get(vendor_id)
        
#         if not vendor:
#             return jsonify({'error': 'Vendor not found'}), 404
        
#         data = request.get_json()
        
#         # Update fields
#         if 'name' in data:
#             vendor.name = data['name']
#         if 'email' in data:
#             vendor.email = data['email']
#         if 'phone' in data:
#             vendor.phone = data['phone']
#         if 'location' in data:
#             vendor.location = data['location']
#         if 'status' in data:
#             vendor.status = data['status']
#         if 'ship_code' in data:
#             vendor.ship_code = data['ship_code']
#         if 'ship_name' in data:
#             vendor.ship_name = data['ship_name']
#         if 'vendor_code' in data:
#             vendor.vendor_code = data['vendor_code']
#         if 'region_code' in data:
#             vendor.region_code = data['region_code']
        
#         db.session.commit()
        
#         return jsonify({
#             'message': 'Vendor updated successfully',
#             'vendor': vendor.to_dict()
#         }), 200
    
#     except Exception as e:
#         db.session.rollback()
#         return jsonify({'error': str(e)}), 500


# @api_bp.route('/vendors/<int:vendor_id>', methods=['DELETE'])
# def delete_vendor(vendor_id):
#     """Delete a vendor"""
#     try:
#         vendor = Vendor.query.get(vendor_id)
        
#         if not vendor:
#             return jsonify({'error': 'Vendor not found'}), 404
        
#         db.session.delete(vendor)
#         db.session.commit()
        
#         return jsonify({'message': 'Vendor deleted successfully'}), 200
    
#     except Exception as e:
#         db.session.rollback()
#         return jsonify({'error': str(e)}), 500


# # ==================== SHIP CODE ENDPOINTS ====================

# @api_bp.route('/ship-codes', methods=['GET'])
# def get_ship_codes():
#     """Get all ship codes"""
#     try:
#         ship_codes = ShipCode.query.all()
#         return jsonify([code.to_dict() for code in ship_codes]), 200
    
#     except Exception as e:
#         return jsonify({'error': str(e)}), 500


# @api_bp.route('/ship-codes', methods=['POST'])
# def create_ship_code():
#     """Create a new ship code"""
#     try:
#         data = request.get_json()
        
#         if not data.get('code') or not data.get('ship_name'):
#             return jsonify({'error': 'Code and ship_name are required'}), 400
        
#         # Check if ship code already exists
#         existing = ShipCode.query.filter_by(code=data.get('code')).first()
#         if existing:
#             return jsonify({'error': 'Ship code already exists'}), 400
        
#         ship_code = ShipCode(
#             code=data.get('code'),
#             ship_name=data.get('ship_name')
#         )
        
#         db.session.add(ship_code)
#         db.session.commit()
        
#         return jsonify({
#             'message': 'Ship code created successfully',
#             'ship_code': ship_code.to_dict()
#         }), 201
    
#     except Exception as e:
#         db.session.rollback()
#         return jsonify({'error': str(e)}), 500


# @api_bp.route('/ship-codes/<int:ship_code_id>', methods=['GET'])
# def get_ship_code(ship_code_id):
#     """Get a specific ship code"""
#     try:
#         ship_code = ShipCode.query.get(ship_code_id)
        
#         if not ship_code:
#             return jsonify({'error': 'Ship code not found'}), 404
        
#         return jsonify(ship_code.to_dict()), 200
    
#     except Exception as e:
#         return jsonify({'error': str(e)}), 500


# # ==================== VENDOR CODE ENDPOINTS ====================

# @api_bp.route('/vendor-codes', methods=['GET'])
# def get_vendor_codes():
#     """Get vendor codes by ship code
#     Query params: shipCode
#     """
#     ship_code = request.args.get('shipCode')
    
#     if not ship_code:
#         return jsonify({'error': 'Ship code is required'}), 400
    
#     try:
#         # Find the ship code ID
#         ship_code_obj = ShipCode.query.filter_by(code=ship_code).first()
        
#         if not ship_code_obj:
#             return jsonify({
#                 'vendorCodes': [],
#                 'message': 'No ship code found for the given code'
#             }), 200
        
#         # Get vendor codes for this ship code
#         vendor_codes = VendorCode.query.filter_by(
#             ship_code_id=ship_code_obj.id
#         ).all()
        
#         return jsonify({
#             'vendorCodes': [vc.code for vc in vendor_codes]
#         }), 200
    
#     except Exception as e:
#         return jsonify({'error': str(e)}), 500


# @api_bp.route('/vendor-codes', methods=['POST'])
# def create_vendor_code():
#     """Create a new vendor code"""
#     try:
#         data = request.get_json()
        
#         required_fields = ['code', 'ship_code_id']
#         if not all(field in data for field in required_fields):
#             return jsonify({'error': 'Missing required fields'}), 400
        
#         # Check if ship code exists
#         ship_code = ShipCode.query.get(data.get('ship_code_id'))
#         if not ship_code:
#             return jsonify({'error': 'Ship code not found'}), 404
        
#         # Check for duplicates
#         existing = VendorCode.query.filter_by(
#             code=data.get('code'),
#             ship_code_id=data.get('ship_code_id')
#         ).first()
        
#         if existing:
#             return jsonify({'error': 'Vendor code already exists for this ship code'}), 400
        
#         vendor_code = VendorCode(
#             code=data.get('code'),
#             ship_code_id=data.get('ship_code_id'),
#             description=data.get('description')
#         )
        
#         db.session.add(vendor_code)
#         db.session.commit()
        
#         return jsonify({
#             'message': 'Vendor code created successfully',
#             'vendor_code': vendor_code.to_dict()
#         }), 201
    
#     except Exception as e:
#         db.session.rollback()
#         return jsonify({'error': str(e)}), 500


# # ==================== PRODUCT ENDPOINTS ====================

# @api_bp.route('/products', methods=['GET'])
# def get_products():
#     """Get all products"""
#     try:
#         products = Product.query.all()
#         return jsonify([product.to_dict() for product in products]), 200
    
#     except Exception as e:
#         return jsonify({'error': str(e)}), 500


# @api_bp.route('/products', methods=['POST'])
# def create_product():
#     """Create a new product"""
#     try:
#         data = request.get_json()
        
#         if not data.get('id') or not data.get('name'):
#             return jsonify({'error': 'Product ID and name are required'}), 400
        
#         # Check if product already exists
#         existing = Product.query.get(data.get('id'))
#         if existing:
#             return jsonify({'error': 'Product already exists'}), 400
        
#         product = Product(
#             id=data.get('id'),
#             name=data.get('name'),
#             description=data.get('description')
#         )
        
#         db.session.add(product)
#         db.session.commit()
        
#         return jsonify({
#             'message': 'Product created successfully',
#             'product': product.to_dict()
#         }), 201
    
#     except Exception as e:
#         db.session.rollback()
#         return jsonify({'error': str(e)}), 500


# @api_bp.route('/products/<product_id>/vendors', methods=['POST'])
# def add_vendor_to_product(product_id):
#     """Add a vendor to a product"""
#     try:
#         data = request.get_json()
#         vendor_id = data.get('vendor_id')
        
#         if not vendor_id:
#             return jsonify({'error': 'Vendor ID is required'}), 400
        
#         product = Product.query.get(product_id)
#         if not product:
#             return jsonify({'error': 'Product not found'}), 404
        
#         vendor = Vendor.query.get(vendor_id)
#         if not vendor:
#             return jsonify({'error': 'Vendor not found'}), 404
        
#         # Check if association already exists
#         if vendor in product.vendors:
#             return jsonify({'message': 'Vendor already associated with product'}), 200
        
#         product.vendors.append(vendor)
#         db.session.commit()
        
#         return jsonify({'message': 'Vendor added to product successfully'}), 200
    
#     except Exception as e:
#         db.session.rollback()
#         return jsonify({'error': str(e)}), 500


# # ==================== COMMENT ENDPOINTS ====================

# @api_bp.route('/comments', methods=['GET'])
# def get_comments():
#     """Get comments for a vendor and product
#     Query params: vendorId, productId
#     """
#     vendor_id = request.args.get('vendorId')
#     product_id = request.args.get('productId')
    
#     if not vendor_id or not product_id:
#         return jsonify({'error': 'Vendor ID and Product ID are required'}), 400
    
#     try:
#         comments = Comment.query.filter_by(
#             vendor_id=vendor_id,
#             product_id=product_id
#         ).order_by(Comment.timestamp.desc()).all()
        
#         return jsonify([comment.to_dict() for comment in comments]), 200
    
#     except Exception as e:
#         return jsonify({'error': str(e)}), 500


# @api_bp.route('/comments', methods=['POST'])
# def add_comment():
#     """Add a comment to a vendor for a product"""
#     try:
#         data = request.get_json()
        
#         # Validate required fields
#         required_fields = ['vendorId', 'productId', 'text']
#         if not all(field in data for field in required_fields):
#             return jsonify({'error': 'Missing required fields: vendorId, productId, text'}), 400
        
#         # Check if vendor exists
#         vendor = Vendor.query.get(data.get('vendorId'))
#         if not vendor:
#             return jsonify({'error': 'Vendor not found'}), 404
        
#         # Check if product exists
#         product = Product.query.get(data.get('productId'))
#         if not product:
#             return jsonify({'error': 'Product not found'}), 404
        
#         # Create comment
#         comment = Comment(
#             vendor_id=data.get('vendorId'),
#             product_id=data.get('productId'),
#             text=data.get('text'),
#             created_by=data.get('created_by', 'Anonymous'),
#             timestamp=datetime.fromisoformat(data.get('timestamp')) if data.get('timestamp') else datetime.utcnow()
#         )
        
#         db.session.add(comment)
#         db.session.commit()
        
#         return jsonify({
#             'message': 'Comment added successfully',
#             'comment': comment.to_dict()
#         }), 201
    
#     except ValueError as e:
#         return jsonify({'error': f'Invalid data format: {str(e)}'}), 400
#     except Exception as e:
#         db.session.rollback()
#         return jsonify({'error': str(e)}), 500


# @api_bp.route('/comments/<int:comment_id>', methods=['DELETE'])
# def delete_comment(comment_id):
#     """Delete a comment"""
#     try:
#         comment = Comment.query.get(comment_id)
        
#         if not comment:
#             return jsonify({'error': 'Comment not found'}), 404
        
#         db.session.delete(comment)
#         db.session.commit()
        
#         return jsonify({'message': 'Comment deleted successfully'}), 200
    
#     except Exception as e:
#         db.session.rollback()
#         return jsonify({'error': str(e)}), 500


# # ==================== HEALTH CHECK ====================

# @api_bp.route('/health', methods=['GET'])
# def health_check():
#     """Health check endpoint"""
#     return jsonify({
#         'status': 'healthy',
#         'message': 'Vendor Management System API is running'
#     }), 200

from flask import Blueprint, jsonify, request
import pyodbc
from config import SERVER_NAME, YOUR_DATABASE

api_bp = Blueprint('api', __name__)

def get_connection():
    conn = pyodbc.connect(
        f"DRIVER={{ODBC Driver 17 for SQL Server}};"
        f"SERVER={SERVER_NAME};"
        f"DATABASE={YOUR_DATABASE};"
        "Trusted_Connection=yes;"
    )
    return conn
@api_bp.route('/product-details', methods = ['GET'])
def get_product_details_by_product_id():
    product_id = request.args.get("productId")

    if not product_id:
        return jsonify({'error': 'Product ID is required.'}), 400

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT ProductName, Department,
                    Category, SubCategory,
                       ProductTypeName, IsActive
            FROM [RApolloDWH].[dbo].[ERP_Product]
            WHERE ProductCode = ?
        """, (product_id,))
        row = cursor.fetchone()

        if row:
            data = {
                'ProductName': row[0],
                'Department': row[1],
                'Category': row[2],
                'SubCategory': row[3],
                'ProductTypeName': row[4],
                'Status': row[5]
            }
            return jsonify(data), 200
        else:
            return jsonify({'error': 'Product not found.'}), 404

    except Exception as e:
        print("The exception while getting product details by product id is:", str(e))
        return jsonify({'error': str(e)}), 500

@api_bp.route('/vendors', methods = ['GET'])
def get_data_by_product_id():
    product_id = request.args.get("productId")

    if not product_id:
        return jsonify({'error': 'Product ID is required.'}), 400

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT a.ProductCode,
            a.ProductName,
            b.[ShipCode],
            b.ShipName,
            b.[VendorCode],
            b.[VendorName],
            b.[RegionCode],
            b.[RegionName]
            FROM [RApolloDWH].[dbo].[ERP_Product] a
            INNER JOIN 
            (
            SELECT DISTINCT
                    ProductCode
                ,[ShipCode]
                ,ShipName
                ,[VendorCode]
                ,[VendorName]
                ,[RegionCode]
                ,[RegionName]      
            FROM [RApolloDWH].[dbo].[IC_PurchaseOrder]
            ) b
            on a.ProductCode= b.ProductCode
            WHERE a.ProductCode = ?
        """, (product_id,))
        rows = cursor.fetchall()

        columns = [col[0] for col in cursor.description]

        data = [dict(zip(columns, row)) for row in rows]
        print("The data is:", data)
        return jsonify(data), 200

    except Exception as e:
        print("The exception while getting data by product id is:", str(e))
        return jsonify({'error': str(e)}), 500

@api_bp.route('/ship-codes', methods = ["GET"])
def get_distinct_ship_codes_by_product_id():

    product_id = request.args.get("productId")
    if not product_id:
        return jsonify({'error': 'Product ID is required.'}), 400

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT DISTINCT	
            [ShipCode]   
            FROM [RApolloDWH].[dbo].[IC_PurchaseOrder]
            WHERE ProductCode = ?
        """, (product_id,))

        result = cursor.fetchall()
        ship_codes = [row[0] for row in result]

        return jsonify(ship_codes), 200
    except Exception as e:
        print("The exception while getting distinct ship codes by product id is:", str(e))
        return jsonify({'error': str(e)}), 500
    
@api_bp.route('/vendor-codes', methods = ["GET"])
def get_vendor_codes_by_product_id_ship_code():
    product_id = request.args.get("productId")
    ship_code = request.args.get("shipCode")

    if not product_id or not ship_code:
        return jsonify({'error': 'Product Id and Ship Code are required parameters.'}), 400

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT DISTINCT	
            [VendorCode]   
            FROM [RApolloDWH].[dbo].[IC_PurchaseOrder]
            WHERE ProductCode = ?
            AND ShipCode = ?
        """, (product_id, ship_code))

        result = cursor.fetchall()
        vendor_codes = [row[0] for row in result]

        return jsonify(vendor_codes), 200

    except Exception as e:
        print("The exception while getting vendor codes is: ", str(e))
        return jsonify({'error': str(e)}), 500

@api_bp.route('/add-comment-data', methods = ['POST'])
def add_comment_data():
    data = request.get_json()

    try:
        conn = get_connection()
        cursor = conn.cursor()

        # Assuming the incoming data has 'vendorData' and 'commentData' keys
        vendor_data = data.get('vendorData')
        comment_data = data.get('commentData')

        if not vendor_data or not comment_data:
            return jsonify({'error': 'Both vendorData and commentData are required.'}), 400

        # Extract necessary fields from vendor_data and comment_data
        product_code = vendor_data.get('ProductCode')
        ship_code = vendor_data.get('ShipCode')
        vendor_code = vendor_data.get('VendorCode')
        comment_text = comment_data.get('text')
        created_by = comment_data.get('created_by', 'Anonymous')
        if not product_code or not ship_code or not vendor_code or not comment_text:
            return jsonify({'error': 'Missing required fields in vendorData or commentData.'}), 400
        
        # check if the product, ship code and vendor code combination exists in the database
        cursor.execute("""
            SELECT 1 FROM [RApolloDWH].[dbo].[Product_Management]
            WHERE ProductCode = ? AND ShipCode = ? AND VendorCode = ?
        """, (product_code, ship_code, vendor_code))

        if not cursor.fetchone():
            cursor.execute("""
                INSERT INTO [RApolloDWH].[dbo].[Product_Management] (ProductCode, ProductName, ShipCode, ShipName, VendorCode, VendorName, RegionCode, RegionName, quality_issue_notes, general_notes, summer_season_notes, winter_season_notes, Date)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (product_code, vendor_data.get('ProductName'), ship_code, vendor_data.get('ShipName'), vendor_code, vendor_data.get('VendorName'), vendor_data.get('RegionCode'), vendor_data.get('RegionName'), comment_data.get('qualityIssueComment'), comment_data.get('generalComment'), comment_data.get('summerSeasonComment'), comment_data.get('winterSeasonComment'), comment_data.get('timestamp')))
        else:
            cursor.execute("""
                UPDATE [RApolloDWH].[dbo].[Product_Management]
                SET quality_issue_notes = ?, general_notes = ?, summer_season_notes = ?, winter_season_notes = ?, Date = ?
                WHERE ProductCode = ? AND ShipCode = ? AND VendorCode = ?
            """, (comment_data.get('qualityIssueComment'), comment_data.get('generalComment'), comment_data.get('summerSeasonComment'), comment_data.get('winterSeasonComment'), comment_data.get('timestamp'), product_code, ship_code, vendor_code))
        return jsonify({'message': 'Comment added successfully'}), 201

    except Exception as e:
        print("The exception while adding comment data is: ", str(e))
        return jsonify({'error': str(e)}), 500

@api_bp.route('/get-existing-comments', methods = ['GET'])
def get_existing_comments():
    product_code = request.args.get("productCode")
    ship_code = request.args.get("shipCode")
    vendor_code = request.args.get("vendorCode")

    if not product_code or not ship_code or not vendor_code:
        return jsonify({'error': 'Product Code, Ship Code and Vendor Code are required parameters.'}), 400

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT quality_issue_notes, general_notes, summer_season_notes, winter_season_notes
            FROM [RApolloDWH].[dbo].[Product_Management]
            WHERE ProductCode = ? AND ShipCode = ? AND VendorCode = ?
        """, (product_code, ship_code, vendor_code))

        row = cursor.fetchone()

        if row:
            comments = {
                'qualityIssueComment': row[0],
                'generalComment': row[1],
                'summerSeasonComment': row[2],
                'winterSeasonComment': row[3]
            }
            return jsonify(comments), 200
        else:
            return jsonify({'message': 'No comments found for the given product, ship code and vendor code combination.'}), 404

    except Exception as e:
        print("The exception while fetching existing comments is: ", str(e))
        return jsonify({'error': str(e)}), 500