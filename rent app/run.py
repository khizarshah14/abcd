from app import create_app, socketio
from whitenoise import WhiteNoise
import os

app = create_app()
# Configure WhiteNoise to serve static files from app/static
# The prefix is usually /static, but Flask handles that. WhiteNoise handles the files.
# We point it to the static folder.
static_folder = os.path.join(os.path.dirname(__file__), 'app', 'static')
app.wsgi_app = WhiteNoise(app.wsgi_app, root=static_folder)

if __name__ == '__main__':
    socketio.run(app, debug=True)
