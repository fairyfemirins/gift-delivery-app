"""
Flask app for Gift Delivery MVP.
Features:
- User registration
- Gift submission
- Delivery tracking
"""
from flask import Flask, render_template, request, redirect, url_for
from models import db, User, Gift, Delivery
import os

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///gifts.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    gifts = Gift.query.all()
    return render_template('index.html', gifts=gifts)

@app.route('/send_gift', methods=['GET', 'POST'])
def send_gift():
    if request.method == 'POST':
        sender_name = request.form['sender_name']
        sender_email = request.form['sender_email']
        sender_phone = request.form['sender_phone']
        sender_address = request.form['sender_address']
        recipient_name = request.form['recipient_name']
        recipient_address = request.form['recipient_address']
        description = request.form['description']
        delivery_instructions = request.form['delivery_instructions']
        
        # Create sender if not exists
        sender = User.query.filter_by(email=sender_email).first()
        if not sender:
            sender = User(
                name=sender_name,
                email=sender_email,
                phone=sender_phone,
                address=sender_address
            )
            db.session.add(sender)
            db.session.commit()
        
        # Create gift
        gift = Gift(
            sender_id=sender.id,
            recipient_name=recipient_name,
            recipient_address=recipient_address,
            description=description,
            delivery_instructions=delivery_instructions
        )
        db.session.add(gift)
        db.session.commit()
        
        return redirect(url_for('index'))
    
    return render_template('send_gift.html')

if __name__ == '__main__':
    app.run(debug=True)