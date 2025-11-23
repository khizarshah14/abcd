from flask import Blueprint, request, jsonify, redirect, url_for, flash
from flask_login import login_required, current_user
from app import db
from app.reviews.models import Review
from app.bookings.models import Booking

reviews_bp = Blueprint('reviews', __name__)

@reviews_bp.route('/<int:booking_id>', methods=['POST'])
@login_required
def create_review(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    
    # Determine if reviewer is renter or owner
    if current_user.id == booking.renter_id:
        reviewee_id = booking.listing.owner_id
    elif current_user.id == booking.listing.owner_id:
        reviewee_id = booking.renter_id
    else:
        return jsonify({'error': 'Unauthorized'}), 403
        
    data = request.form
    
    review = Review(
        booking_id=booking_id,
        reviewer_id=current_user.id,
        reviewee_id=reviewee_id,
        rating=int(data.get('rating')),
        comment=data.get('comment')
    )
    
    db.session.add(review)
    db.session.commit()
    
    flash('Review submitted successfully', 'success')
    return redirect(url_for('main.dashboard'))
