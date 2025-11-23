from app import db

class Booking(db.Model):
    __tablename__ = 'bookings'

    id = db.Column(db.Integer, primary_key=True)
    listing_id = db.Column(db.Integer, db.ForeignKey('listings.id'), nullable=False)
    renter_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date, nullable=False)
    total_price = db.Column(db.Float, nullable=False)
    platform_fee = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(20), default='pending') # pending, accepted, rejected, paid, completed, cancelled
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    updated_at = db.Column(db.DateTime, server_default=db.func.now(), onupdate=db.func.now())

    listing = db.relationship('Listing', backref=db.backref('bookings', lazy=True))
    renter = db.relationship('User', backref=db.backref('bookings', lazy=True))

    def to_dict(self):
        return {
            'id': self.id,
            'listing_id': self.listing_id,
            'renter_id': self.renter_id,
            'start_date': self.start_date.isoformat(),
            'end_date': self.end_date.isoformat(),
            'total_price': self.total_price,
            'status': self.status,
            'listing_title': self.listing.title,
            'renter_name': self.renter.full_name
        }
