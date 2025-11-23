from app import db

class Listing(db.Model):
    __tablename__ = 'listings'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(50), nullable=False)
    price_per_day = db.Column(db.Float, nullable=False)
    deposit_amount = db.Column(db.Float, default=0.0)
    location = db.Column(db.String(200), nullable=False)
    owner_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    is_available = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    updated_at = db.Column(db.DateTime, server_default=db.func.now(), onupdate=db.func.now())

    owner = db.relationship('User', backref=db.backref('listings', lazy=True))
    images = db.relationship('ListingImage', backref='listing', lazy=True, cascade="all, delete-orphan")

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'category': self.category,
            'price_per_day': self.price_per_day,
            'deposit_amount': self.deposit_amount,
            'location': self.location,
            'owner_id': self.owner_id,
            'is_available': self.is_available,
            'images': [img.url for img in self.images],
            'owner_name': self.owner.full_name
        }

class ListingImage(db.Model):
    __tablename__ = 'listing_images'

    id = db.Column(db.Integer, primary_key=True)
    listing_id = db.Column(db.Integer, db.ForeignKey('listings.id'), nullable=False)
    url = db.Column(db.String(500), nullable=False)
