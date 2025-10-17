from flask import Flask
from .config import Config
from .extensions import db, migrate
from flask_cors import CORS

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Inisialisasi Ekstensi
    db.init_app(app)
    migrate.init_app(app, db)
    CORS(app) # Mengizinkan API diakses dari domain lain (frontend)

    # Import model agar terdeteksi oleh Flask-Migrate
    from .models import user

    # Import dan daftarkan Blueprint (untuk routes)
    # (Kita akan isi bagian ini nanti setelah membuat file routes)
    from .routes.users import users_bp
    app.register_blueprint(users_bp)


    return app