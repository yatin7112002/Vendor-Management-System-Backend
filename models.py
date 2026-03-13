# from flask_sqlalchemy import SQLAlchemy
# from datetime import datetime
# import json

# db = SQLAlchemy()

# class Product(db.Model):
#     """Product Model"""
#     __tablename__ = 'products'
    
#     id = db.Column(db.String(50), primary_key=True)
#     name = db.Column(db.String(255), nullable=False)
#     description = db.Column(db.Text)
#     created_at = db.Column(db.DateTime, default=datetime.utcnow)
#     updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
#     # Relationships
#     vendors = db.relationship('Vendor', secondary='product_vendor', backref='products')
#     comments = db.relationship('Comment', backref='product', lazy=True, cascade='all, delete-orphan')
    
#     def to_dict(self):
#         return {
#             'id': self.id,
#             'name': self.name,
#             'description': self.description,
#             'created_at': self.created_at.isoformat() if self.created_at else None,
#             'updated_at': self.updated_at.isoformat() if self.updated_at else None
#         }


# class ShipCode(db.Model):
#     """Ship Code Model"""
#     __tablename__ = 'ship_codes'
    
#     id = db.Column(db.Integer, primary_key=True)
#     code = db.Column(db.String(50), unique=True, nullable=False)
#     ship_name = db.Column(db.String(255), nullable=False)
#     created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
#     # Relationships
#     vendor_codes = db.relationship('VendorCode', backref='ship_code', lazy=True, cascade='all, delete-orphan')
    
#     def to_dict(self):
#         return {
#             'id': self.id,
#             'code': self.code,
#             'ship_name': self.ship_name,
#             'created_at': self.created_at.isoformat() if self.created_at else None
#         }


# class VendorCode(db.Model):
#     """Vendor Code Model - Links vendor codes to ship codes"""
#     __tablename__ = 'vendor_codes'
    
#     id = db.Column(db.Integer, primary_key=True)
#     code = db.Column(db.String(50), nullable=False)
#     ship_code_id = db.Column(db.Integer, db.ForeignKey('ship_codes.id'), nullable=False)
#     description = db.Column(db.Text)
#     created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
#     # Constraint for uniqueness
#     __table_args__ = (db.UniqueConstraint('code', 'ship_code_id', name='unique_vendor_code_per_ship'),)
    
#     def to_dict(self):
#         return {
#             'id': self.id,
#             'code': self.code,
#             'ship_code_id': self.ship_code_id,
#             'description': self.description,
#             'Created_at': self.created_at.isoformat() if self.created_at else None
#         }


# class Vendor(db.Model):
#     """Vendor Model"""
#     __tablename__ = 'vendors'
    
#     id = db.Column(db.Integer, primary_key=True)
#     name = db.Column(db.String(255), nullable=False)
#     email = db.Column(db.String(255))
#     phone = db.Column(db.String(20))
#     location = db.Column(db.String(255))
#     status = db.Column(db.String(50), default='Active')  # Active, Inactive, Suspended
    
#     # Ship and vendor codes
#     ship_code = db.Column(db.String(50), nullable=False)
#     ship_name = db.Column(db.String(255))
#     vendor_code = db.Column(db.String(50), nullable=False)
#     region_code = db.Column(db.String(50))
    
#     created_at = db.Column(db.DateTime, default=datetime.utcnow)
#     updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
#     # Relationships
#     comments = db.relationship('Comment', backref='vendor', lazy=True, cascade='all, delete-orphan')
    
#     # Indexes
#     __table_args__ = (
#         db.Index('idx_ship_code', 'ship_code'),
#         db.Index('idx_vendor_code', 'vendor_code'),
#         db.Index('idx_status', 'status'),
#     )
    
#     def to_dict(self):
#         return {
#             'id': self.id,
#             'name': self.name,
#             'email': self.email,
#             'phone': self.phone,
#             'location': self.location,
#             'status': self.status,
#             'shipCode': self.ship_code,
#             'shipName': self.ship_name,
#             'vendorCode': self.vendor_code,
#             'regionCode': self.region_code,
#             'created_at': self.created_at.isoformat() if self.created_at else None,
#             'updated_at': self.updated_at.isoformat() if self.updated_at else None
#         }


# class Comment(db.Model):
#     """Comment Model"""
#     __tablename__ = 'comments'
    
#     id = db.Column(db.Integer, primary_key=True)
#     vendor_id = db.Column(db.Integer, db.ForeignKey('vendors.id'), nullable=False)
#     product_id = db.Column(db.String(50), db.ForeignKey('products.id'), nullable=False)
#     text = db.Column(db.Text, nullable=False)
#     created_by = db.Column(db.String(255), default='Anonymous')
#     timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
#     # Indexes
#     __table_args__ = (
#         db.Index('idx_vendor_product', 'vendor_id', 'product_id'),
#         db.Index('idx_timestamp', 'timestamp'),
#     )
    
#     def to_dict(self):
#         return {
#             'id': self.id,
#             'vendor_id': self.vendor_id,
#             'product_id': self.product_id,
#             'text': self.text,
#             'created_by': self.created_by,
#             'timestamp': self.timestamp.isoformat() if self.timestamp else None
#         }


# # Association table for many-to-many relationship between products and vendors
# product_vendor = db.Table(
#     'product_vendor',
#     db.Column('product_id', db.String(50), db.ForeignKey('products.id'), primary_key=True),
#     db.Column('vendor_id', db.Integer, db.ForeignKey('vendors.id'), primary_key=True)
# )
