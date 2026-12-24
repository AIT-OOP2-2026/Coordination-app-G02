from pathlib import Path

from peewee import SqliteDatabase

# どのフォルダから起動しても同じ場所に保存する
DATA_DIR = Path(__file__).resolve().parents[2] / 'data'
IMAGE_DIR = DATA_DIR / 'images'

# foreign_keysを有効にすると、存在しない服やコーデを参照する行を保存できなくなる
db = SqliteDatabase(DATA_DIR / 'app.db', pragmas={'foreign_keys': 1})
