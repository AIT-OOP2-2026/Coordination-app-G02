# ちょっとその服どうなん？

自分の持っている服の写真を撮り、項目を決めると、AIがコーディネートを作成するWebアプリです。
お気に入りのコーディネートを保存できます。どんな服があったらオシャレになるかも教えてくれます。

> **開発中です。** 今は全ページの土台（Hello World）とデータベースの表だけがあり、下の機能はこれから作ります。

## 機能（予定）

- [ ] 服の撮影・登録
- [ ] 服の一覧表示・編集・削除
- [ ] 場面と気温に合わせたコーディネートの提案
- [ ] 提案されたコーディネートの評価
- [ ] お気に入りのコーディネートの保存
- [ ] 履歴の表示・並び替え
- [ ] 「どんな服があったらオシャレになるか」のアドバイス

## 画面構成

| 画面 | URL | 内容（予定をふくむ） |
|---|---|---|
| トップ | `/` | 相談への入口 |
| クローゼット | `/items` | 登録した服の一覧 |
| 服の登録 | `/items/new` | 服の撮影、または写真の選択 |
| 服の編集 | `/items/<服の番号>/edit` | 登録した服の情報を直す |
| 相談 | `/consult` | 場面と気温の入力 |
| 提案結果 | `/results/<相談の番号>` | コーディネートの提案、評価、アドバイス |
| 履歴 | `/history` | 過去のコーディネートの一覧、並び替え |

## 起動方法

Python 3とGitが必要です。

```bash
git clone https://github.com/AIT-OOP2-2026/Coordination-app-G02.git
cd Coordination-app-G02
python3 -m pip install -r requirements.txt
python3 app.py
```

ブラウザで http://127.0.0.1:8080 を開きます。止めるときは `Ctrl + C` を押します。

## 開発者向け

### 使った技術

- Python / Flask
- SQLite / peewee
- HTML / CSS

### フォルダ構成

```text
Coordination-app-G02/
├── app.py                 # 起動するファイル
├── requirements.txt       # 必要なライブラリ
├── coordinate/
│   ├── routes/            # 画面ごとの処理
│   ├── templates/         # HTML
│   ├── static/            # CSS
│   └── repositories/      # データベースの表
└── data/                  # 起動すると作られる（GitHubには入れない）
    ├── app.db             # データベース
    └── images/            # 服の写真
```

### データベース

| 表 | 内容 |
|---|---|
| `item` | 服（写真のファイル名、種類、色、季節など） |
| `consultation` | 1回の相談（場面、気温、アドバイス、日時） |
| `outfit` | 提案したコーディネート（似合い度、理由、評価、お気に入り） |
| `outfit_item` | コーディネートと服の対応 |

服の写真は `data/images/` に保存し、データベースにはファイル名だけを入れます。
列の詳細は `coordinate/repositories/tables.py` にあります。
