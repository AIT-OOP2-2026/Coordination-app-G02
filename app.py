from coordinate import create_app

app = create_app()

if __name__ == '__main__':
    # 自分のPCからだけ開ける設定。スマホから開くときはhostを'0.0.0.0'にし、debugをFalseにする
    app.run(host='127.0.0.1', port=8080, debug=True)
