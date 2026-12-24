from flask import Blueprint, render_template

consult_bp = Blueprint('consult', __name__, url_prefix='/consult')


# 相談（場面と気温の入力）
@consult_bp.route('')
def index():
    return render_template('consult.html')
