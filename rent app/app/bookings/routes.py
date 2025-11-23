from flask import Blueprint, request, jsonify
from app import db
from app.bookings.models import Booking
from app.listings.models import Listing
from flask_jwt_extended import jwt_required, get_jwt_identity
from datetime import datetime

bookings_bp = Blueprint('bookings', __name__)

@bookings_bp.route('/', methods=['POST'])
@jwt_required()
def create_booking():
    data = request.get_json()
    renter_id = get_jwt_identity()
    listing = Listing.query.get_or_404(data.get('listing_id'))
    
    start_date = datetime.strptime(data.get('start_date'), '%Y-%m-%d').date()
    end_date = datetime.strptime(data.get('end_date'), '%Y-%m-%d').date()
    
    days = (end_date - start_date).days
    if days <= 0:
        return jsonify({'error': 'Invalid dates'}), 400
        
    total_price = days * listing.price_per_day
    platform_fee = total_price * 0.10 # 10% commission
    
    booking = Booking(
        listing_id=listing.id,
        renter_id=renter_id,
        start_date=start_date,
        end_date=end_date,
        total_price=total_price,
        platform_fee=platform_fee
    )
    
    db.session.add(booking)
    db.session.commit()
    
    return jsonify({'message': 'Booking request sent', 'booking': booking.to_dict()}), 201

@bookings_bp.route('/<int:id>/accept', methods=['POST'])
@jwt_required()
def accept_booking(id):
    current_user_id = get_jwt_identity()
    booking = Booking.query.get_or_404(id)
    
    if booking.listing.owner_id != current_user_id:
        return jsonify({'error': 'Unauthorized'}), 403
        
    booking.status = 'accepted'
    db.session.commit()
    return jsonify({'message': 'Booking accepted', 'booking': booking.to_dict()}), 200

@bookings_bp.route('/<int:id>/reject', methods=['POST'])
@jwt_required()
def reject_booking(id):
    current_user_id = get_jwt_identity()
    booking = Booking.query.get_or_404(id)
    
    if booking.listing.owner_id != current_user_id:
        return jsonify({'error': 'Unauthorized'}), 403
        
    booking.status = 'rejected'
    db.session.commit()
    return jsonify({'message': 'Booking rejected', 'booking': booking.to_dict()}), 200
