from flask import Flask

from .repositories import close_database, initialize_database, open_database
from .routes import blueprints


def create_app():
    app = Flask(__name__)

    # データベースの初期化（テーブルがなければ作る）
    initialize_database()

    # リクエストごとにデータベースを開いて閉じる
    app.before_request(open_database)
    app.teardown_request(close_database)

    # 各Blueprintをアプリケーションに登録
    for blueprint in blueprints:
        app.register_blueprint(blueprint)

    return app
