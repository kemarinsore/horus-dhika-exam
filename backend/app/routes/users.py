from flask import Blueprint, request, jsonify
from app.models.user import User
from app.extensions import db
from werkzeug.security import generate_password_hash

# Membuat Blueprint. 'users' adalah nama blueprint-nya.
users_bp = Blueprint('users', __name__, url_prefix='/users')

@users_bp.route('/register', methods=['POST'])
def register_user():
    data = request.get_json()

    # Validasi sederhana, pastikan semua data ada
    if not data or not all(key in data for key in ['username', 'password', 'email', 'nama']):
        return jsonify({'message': 'Data tidak lengkap!'}), 400

    # Cek apakah username atau email sudah ada
    if User.query.filter_by(username=data['username']).first():
        return jsonify({'message': 'Username sudah digunakan!'}), 409
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'message': 'Email sudah terdaftar!'}), 409

    # Hash password sebelum disimpan! JANGAN PERNAH SIMPAN PASSWORD POLOSAN.
    hashed_password = generate_password_hash(data['password'])

    # Buat objek User baru
    new_user = User(
        username=data['username'],
        password=hashed_password,
        email=data['email'],
        nama=data['nama']
    )

    # Simpan ke database
    db.session.add(new_user)
    db.session.commit()

    return jsonify({'message': 'Registrasi berhasil'}), 201