from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from flask_jwt_extended import JWTManager
from flask_socketio import SocketIO
from flask_admin import Admin
from flask_babel import Babel
from config import Config

db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()
jwt = JWTManager()
socketio = SocketIO()
admin = Admin()
babel = Babel()

@babel.localeselector
def get_locale():
    # Try to get from URL parameter first, then cookie, then best match
    lang = request.args.get('lang')
    if lang:
        return lang
    return request.accept_languages.best_match(['en', 'ur'])

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    jwt.init_app(app)
    socketio.init_app(app)
    admin.init_app(app)
    babel.init_app(app)

    # Admin Views
    from app.admin.views import SecureModelView
    from app.auth.models import User
    from app.listings.models import Listing
    from app.bookings.models import Booking
    from app.reviews.models import Review
    
    admin.add_view(SecureModelView(User, db.session))
    admin.add_view(SecureModelView(Listing, db.session))
    admin.add_view(SecureModelView(Booking, db.session))
    admin.add_view(SecureModelView(Review, db.session))

    # Register Blueprints
    from app.auth.routes import auth_bp
    from app.listings.routes import listings_bp
    from app.bookings.routes import bookings_bp
    
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(listings_bp, url_prefix='/listings')
    app.register_blueprint(bookings_bp, url_prefix='/bookings')
    
    from app.main.routes import main_bp
    app.register_blueprint(main_bp)

    from app.messaging.routes import messaging_bp
    app.register_blueprint(messaging_bp, url_prefix='/messaging')

    from app.reviews.routes import reviews_bp
    app.register_blueprint(reviews_bp, url_prefix='/reviews')

    import app.messaging.events

    return app
