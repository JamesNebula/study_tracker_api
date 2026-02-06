from flask import Blueprint

tasks_bp = Blueprint('tasks', __name__)

@tasks_bp.route('/test')
def test():
    return {'message': 'Tasks blueprint working!'}, 200