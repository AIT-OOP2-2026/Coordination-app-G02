from flask import Blueprint, render_template

history_bp = Blueprint('history', __name__, url_prefix='/history')


# コーデの履歴
@history_bp.route('')
def index():
    return render_template('history.html')
