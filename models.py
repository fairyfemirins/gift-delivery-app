"""
SQLite models for Gift Delivery App.
Tables: Users, Gifts, Deliveries.
"""
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    address = db.Column(db.String(200), nullable=False)
    
    def __repr__(self):
        return f'<User {self.name}>'

class Gift(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    sender_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    recipient_name = db.Column(db.String(80), nullable=False)
    recipient_address = db.Column(db.String(200), nullable=False)
    description = db.Column(db.String(500), nullable=False)
    delivery_instructions = db.Column(db.String(500), nullable=True)
    status = db.Column(db.String(20), default='pending')  # pending, in_transit, delivered
    
    sender = db.relationship('User', backref=db.backref('gifts', lazy=True))
    
    def __repr__(self):
        return f'<Gift {self.id} to {self.recipient_name}>'

class Delivery(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    gift_id = db.Column(db.Integer, db.ForeignKey('gift.id'), nullable=False)
    courier_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    pickup_time = db.Column(db.DateTime, nullable=True)
    delivery_time = db.Column(db.DateTime, nullable=True)
    notes = db.Column(db.String(500), nullable=True)
    
    gift = db.relationship('Gift', backref=db.backref('deliveries', lazy=True))
    courier = db.relationship('User', backref=db.backref('deliveries', lazy=True))
    
    def __repr__(self):
        return f'<Delivery {self.id} for Gift {self.gift_id}>'