from flask import Blueprint, render_template

items_bp = Blueprint('items', __name__, url_prefix='/items')


# クローゼット（服の一覧）
@items_bp.route('')
def index():
    return render_template('items.html')


# 服の登録
@items_bp.route('/new')
def new():
    return render_template('item_form.html', item_id=None)


# 服の編集（登録と同じHTMLを使う）
@items_bp.route('/<int:item_id>/edit')
def edit(item_id):
    return render_template('item_form.html', item_id=item_id)
