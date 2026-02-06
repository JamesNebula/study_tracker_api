from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import Task
from datetime import date

tasks_bp = Blueprint('tasks', __name__)

@tasks_bp.route('/', methods=['POST'])
@jwt_required()
def create_task():
    current_user_id = int(get_jwt_identity())
    data = request.get_json()

    if not data:
        return jsonify({'error': 'No JSON data provided'}), 400
    
    title = data.get('title')
    due_date_str = data.get('due_date')

    if not title or not due_date_str:
        return jsonify({'error': 'Title and Due date required'}), 400
    
    # Parse date 
    try:
        due_date = date.fromisoformat(due_date_str)
    except ValueError:
        return jsonify({'error': 'Invalid date format. use YYYY-MM-DD'}), 400
    
    #create task
    task = Task(
        user_id=current_user_id,
        title=title,
        description=data.get('description', ''),
        due_date=due_date,
        completed=False
    )
    db.session.add(task)
    db.session.commit()

    return jsonify(task.to_dict()), 201