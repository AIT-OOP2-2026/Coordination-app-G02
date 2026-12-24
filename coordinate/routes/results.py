from flask import Blueprint, render_template

results_bp = Blueprint('results', __name__, url_prefix='/results')


# 提案結果
@results_bp.route('/<int:consultation_id>')
def show(consultation_id):
    return render_template('results.html', consultation_id=consultation_id)
