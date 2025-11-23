from flask import Blueprint, jsonify, request, render_template
from flask_login import login_required, current_user
from app import db
from app.messaging.models import Message
from app.bookings.models import Booking

messaging_bp = Blueprint('messaging', __name__)

@messaging_bp.route('/<int:booking_id>', methods=['GET'])
@login_required
def get_messages(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    
    # Ensure user is part of the booking
    if current_user.id != booking.renter_id and current_user.id != booking.listing.owner_id:
        return jsonify({'error': 'Unauthorized'}), 403
        
    messages = Message.query.filter_by(booking_id=booking_id).order_by(Message.timestamp.asc()).all()
    return jsonify([m.to_dict() for m in messages])

@messaging_bp.route('/chat/<int:booking_id>', methods=['GET'])
@login_required
def chat_view(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    if current_user.id != booking.renter_id and current_user.id != booking.listing.owner_id:
        return "Unauthorized", 403
    return render_template('messaging/chat.html', booking=booking)
