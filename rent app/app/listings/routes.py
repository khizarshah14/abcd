from flask import Blueprint, request, jsonify, render_template, redirect, url_for, flash
from app import db
from app.listings.models import Listing, ListingImage
from flask_login import login_required, current_user
from app.utils.s3 import upload_file_to_s3

listings_bp = Blueprint('listings', __name__)

@listings_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create_listing():
    if request.method == 'POST':
        data = request.form
        
        listing = Listing(
            title=data.get('title'),
            description=data.get('description'),
            category=data.get('category'),
            price_per_day=float(data.get('price_per_day')),
            deposit_amount=float(data.get('deposit_amount') or 0),
            location=data.get('location'),
            owner_id=current_user.id
        )
        
        db.session.add(listing)
        db.session.commit()
        
        # Handle Image Uploads
        if 'images' in request.files:
            files = request.files.getlist('images')
            for file in files:
                if file.filename != '':
                    image_url = upload_file_to_s3(file)
                    if image_url:
                        img = ListingImage(listing_id=listing.id, url=image_url)
                        db.session.add(img)
            db.session.commit()
            
        flash('Listing created successfully!', 'success')
        return redirect(url_for('main.dashboard'))
        
    return render_template('listings/create.html')

@listings_bp.route('/', methods=['GET'])
def get_listings():
    # API endpoint (kept for reference or mobile app)
    category = request.args.get('category')
    location = request.args.get('location')
    
    query = Listing.query.filter_by(is_available=True)
    
    if category:
        query = query.filter(Listing.category.ilike(f'%{category}%'))
    if location:
        query = query.filter(Listing.location.ilike(f'%{location}%'))
        
    listings = query.all()
    return jsonify([l.to_dict() for l in listings]), 200

@listings_bp.route('/<int:id>', methods=['GET'])
def get_listing(id):
    listing = Listing.query.get_or_404(id)
    # If request accepts HTML, render template (TODO: create detail template)
    # For now returning JSON for API, but we can add template support later
    return jsonify(listing.to_dict()), 200

@listings_bp.route('/<int:id>/delete', methods=['POST'])
@login_required
def delete_listing(id):
    listing = Listing.query.get_or_404(id)
    
    if listing.owner_id != current_user.id:
        flash('Unauthorized', 'danger')
        return redirect(url_for('main.dashboard'))
        
    db.session.delete(listing)
    db.session.commit()
    flash('Listing deleted', 'success')
    return redirect(url_for('main.dashboard'))
