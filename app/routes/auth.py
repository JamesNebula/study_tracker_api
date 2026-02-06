from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, create_refresh_token, jwt_required, get_jwt_identity
from app import db
from app.models import User


auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()

    if not data:
        return jsonify({'error': 'No JSON data provided'}), 400
    
    username = data.get('username')
    email = data.get('email')
    password = data.get('password')

    if not username or not email or not password:
        return jsonify({'error': 'Username, email, and password required'}), 400
    
    # Check for existing user
    if User.query.filter_by(username=username).first():
        return jsonify({'error': 'Username already exists'}), 409
    
    if User.query.filter_by(email=email).first():
        return jsonify({'error': 'Email already registered'}), 409
    
    # Create user
    user = User(username=username, email=email) # type: ignore
    print(f"DEBUG: Before set_password - password_hash = {user.password_hash}")
    user.set_password(password)
    print(f"DEBUG: After set_password - password_hash = {user.password_hash[:30] if user.password_hash else 'None'}")

    db.session.add(user)
    db.session.commit()
    print(f"DEBUG: After commit - password_hash = {user.password_hash[:30] if user.password_hash else 'None'}")
    
    return jsonify({
        'message': 'User created successfully',
        'user': user.to_dict()
    }), 201

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()

    if not data:
        return jsonify({'error': 'No JSON data provided'}), 400
    
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({'error': 'Username and password required'}), 400
    
    # look up user
    user = User.query.filter_by(username=username).first()
    
    #verify password
    if not user or not user.check_password(password):
        return jsonify({'error': 'Invalid credentials'}), 401
    
    #Create JWT tokens
    access_token = create_access_token(identity=str(user.id))
    refresh_token = create_refresh_token(identity=str(user.id))
    
    # return user data
    return jsonify({
        'message': 'Login successful',
        'access_token': access_token,
        'refresh_token': refresh_token,
        'user': user.to_dict()
    }), 200

@auth_bp.route('/protected', methods=['GET'])
@jwt_required()
def protected():
    current_user_id = get_jwt_identity()
    user = User.query.get(int(current_user_id))

    return jsonify({
        'message': 'Access granted to protected endpoint',
        'logged_in_as': user.to_dict() if user else None
    }), 200