from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app import db
from app.listings.models import Listing
from app.bookings.models import Booking

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    listings = Listing.query.filter_by(is_available=True).all()
    return render_template('index.html', listings=listings)

@main_bp.route('/dashboard')
@login_required
def dashboard():
    my_listings = Listing.query.filter_by(owner_id=current_user.id).all()
    my_bookings = Booking.query.filter_by(renter_id=current_user.id).all()
    incoming_bookings = Booking.query.join(Listing).filter(Listing.owner_id == current_user.id).all()
    return render_template('dashboard.html', my_listings=my_listings, my_bookings=my_bookings, incoming_bookings=incoming_bookings)

@main_bp.route('/create-listing', methods=['GET', 'POST'])
@login_required
def create_listing():
    if request.method == 'POST':
        # Logic to create listing (simplified for now, ideally reuse service layer)
        # For MVP, we might need to duplicate logic or refactor routes to be more reusable
        pass
    return render_template('listings/create.html')
