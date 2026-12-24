from .consult import consult_bp
from .dashboard import dashboard_bp
from .history import history_bp
from .items import items_bp
from .results import results_bp

# 画面を増やしたら、ここにも追加する
blueprints = [
    dashboard_bp,
    items_bp,
    consult_bp,
    results_bp,
    history_bp,
]
