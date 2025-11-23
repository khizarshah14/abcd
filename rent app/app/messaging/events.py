from flask_socketio import emit, join_room, leave_room
from flask_login import current_user
from app import socketio, db
from app.messaging.models import Message
from app.bookings.models import Booking

@socketio.on('join')
def on_join(data):
    booking_id = data['booking_id']
    booking = Booking.query.get(booking_id)
    
    if current_user.is_authenticated and (current_user.id == booking.renter_id or current_user.id == booking.listing.owner_id):
        join_room(booking_id)
        emit('status', {'msg': current_user.full_name + ' has entered the room.'}, room=booking_id)

@socketio.on('message')
def handle_message(data):
    booking_id = data['booking_id']
    content = data['message']
    
    booking = Booking.query.get(booking_id)
    if current_user.is_authenticated and (current_user.id == booking.renter_id or current_user.id == booking.listing.owner_id):
        message = Message(booking_id=booking_id, sender_id=current_user.id, content=content)
        db.session.add(message)
        db.session.commit()
        
        emit('message', message.to_dict(), room=booking_id)
