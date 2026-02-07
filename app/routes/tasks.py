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

@tasks_bp.route('/', methods=['GET'])
@jwt_required()
def get_tasks():
    current_user_id = int(get_jwt_identity())
    due_date_str = request.args.get('date')

    if not due_date_str:
        return jsonify({'error': 'Date parameter required (YYYY-MM-DD)'}), 400
    
    # parse date
    try:
        due_date = date.fromisoformat(due_date_str)
    except ValueError:
        return jsonify({'error': 'Invalid date format'}), 400
    
    # Query tasks for this user + date
    tasks = Task.query.filter_by(
        user_id=current_user_id,
        due_date=due_date
    ).order_by(Task.created_at.desc()).all()

    return jsonify([task.to_dict() for task in tasks]), 200

@tasks_bp.route('/<int:task_id>/complete', methods=['PATCH'])
@jwt_required()
def toggle_complete(task_id):
    current_user_id = int(get_jwt_identity())

    task = Task.query.filter_by(id=task_id, user_id=current_user_id).first()
    if not task:
        return jsonify({'error': 'Task not found'}), 404
    
    #Toggle completion
    task.completed = not task.completed

    # set/Unset completed_at timestamp
    from datetime import datetime, timezone
    if task.completed:
        task.completed_at = datetime.now(timezone.utc)
    else:
        task.completed_at = None

    db.session.commit()

    return jsonify(task.to_dict()), 200