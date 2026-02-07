from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import JournalEntry
from datetime import date

journal_bp = Blueprint('journal', __name__)

@journal_bp.route('/', methods=['POST'])
@jwt_required() 
def create_journal_entry():
    current_user_id = int(get_jwt_identity())
    data = request.get_json()

    if not data:
        return jsonify({'error': 'No JSON data provided'}), 400
    
    content = data.get('content')

    if not content or not content.strip():
        return jsonify({'error': 'Content is required'}), 400
    
    # parse date
    date_str = data.get('date')
    if date_str:
        try:
            entry_date = date.fromisoformat(date_str)
        except ValueError:
            return jsonify({'error', 'Invalid date format. Use YYYY-MM-DD'}), 400
    else:
        entry_date = date.today()

    #Check for existing entry
    existing = JournalEntry.query.filter_by(
        user_id=current_user_id,
        date=entry_date
    ).first()

    if existing:
        return jsonify({
            'error': 'Journal entry already exists for this date',
            'existing_entry': existing.to_dict()
        }), 409
    
    # Create journal entry
    entry = JournalEntry(
        user_id=current_user_id,
        content=content.strip(),
        date=entry_date
    )

    db.session.add(entry)
    db.session.commit()

    return jsonify(entry.to_dict()), 201

@journal_bp.route('/', methods=['GET'])
@jwt_required()
def get_journal_entry():
    current_user_id = int(get_jwt_identity())
    date_str = request.args.get('date')
    
    if not date_str:
        return jsonify({'error': 'Date parameter required (YYYY-MM-DD)'}), 400
    
    # Parse date
    try:
        entry_date = date.fromisoformat(date_str)
    except ValueError:
        return jsonify({'error': 'Invalid date format'}), 400
    
    # Query entry
    entry = JournalEntry.query.filter_by(
        user_id=current_user_id,
        date=entry_date
    ).first()
    
    if not entry:
        return jsonify({'error': 'No journal entry found for this date'}), 404
    
    return jsonify(entry.to_dict()), 200