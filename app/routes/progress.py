from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import Task
from datetime import date
from sqlalchemy import func

progress_bp = Blueprint('progress', __name__)

@progress_bp.route('/monthly')
@jwt_required()
def get_monthly_progress():
    current_user_id = int(get_jwt_identity())

    # get month parameter
    month_str = request.args.get('month')
    if month_str:
        try:
            year, month = map(int, month_str.split('-'))
            start_date = date(year, month, 1)
            # calculation of end of month
            if month == 12:
                end_date = date(year + 1, 1, 1)
            else:
                end_date = date(year, month + 1, 1)
        except (ValueError, AttributeError):
            return jsonify({'error': 'Invalid month format. use (YYYY-MM)'}), 400
    
    else:
        #default to current month
        today = date.today()
        start_date = date(today.year, today.month, 1)
        if today.month == 12:
            end_date = date(today.year + 1, 1, 1)
        else:
            end_date = date(today.year, today.month + 1, 1)

    # Query tasks for this month
    tasks = Task.query.filter(
    Task.user_id == current_user_id,
    Task.due_date >= start_date.isoformat(),  # Convert to string
    Task.due_date < end_date.isoformat()      # Convert to string
    ).all()

    # Calculate statistics
    total_tasks = len(tasks)
    completed_tasks = sum(1 for t in tasks if t.completed)
    completion_rate = (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0.0

    # Calculate streak 
    # Get all completed task dates for this month
    completed_dates = sorted(set(
        t.due_date for t in tasks if t.completed
    ))

    # Calculate longest streak
    longest_streak = 0
    current_streak = 0

    if completed_dates:
        current_streak = 1
        longest_streak = 1

        for i in range(1, len(completed_dates)):
            prev_date = completed_dates[i - 1]
            curr_date = completed_dates[i]

            # Check if consecutive days
            if (curr_date - prev_date).days == 1:
                current_streak += 1
                longest_streak = max(longest_streak, current_streak)
            else:
                current_streak = 1

    return jsonify({
        'month': start_date.strftime('%Y-%m'),
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'completion_rate': round(completion_rate, 2),
        'longest_streak_days': longest_streak,
        'tasks': [task.to_dict() for task in tasks]
    }), 200
