from flask import Flask
from config import Config
from parking_lot_system.database import db
from parking_lot_system.views.main_views import main_bp
from parking_lot_system.views.admin_views import admin_bp
from parking_lot_system.views.api_views import api_bp

import logging
import time

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

# Custom Jinja2 filter for formatting timestamps
@app.template_filter('format_time')
def format_time(timestamp):
    if timestamp:
        return time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(timestamp))
    return 'N/A'

app.register_blueprint(main_bp)
app.register_blueprint(admin_bp, url_prefix='/admin')
app.register_blueprint(api_bp, url_prefix='/api')

# Configure logging
logging.basicConfig(level=logging.INFO)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0')
