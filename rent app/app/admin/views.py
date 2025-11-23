from flask_admin.contrib.sqla import ModelView
from flask_login import current_user
from flask import redirect, url_for

class SecureModelView(ModelView):
    def is_accessible(self):
        # For MVP, just check if user is logged in (ideally check for admin role)
        return current_user.is_authenticated and current_user.email == 'admin@example.com'

    def inaccessible_callback(self, name, **kwargs):
        return redirect(url_for('auth.login'))
