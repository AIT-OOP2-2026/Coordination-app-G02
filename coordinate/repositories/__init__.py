from .db import DATA_DIR, IMAGE_DIR, db
from .tables import Consultation, Item, Outfit, OutfitItem

# テーブルを増やしたら、ここにも追加する
TABLES = [
    Item,
    Consultation,
    Outfit,
    OutfitItem,
]


def initialize_database():
    IMAGE_DIR.mkdir(parents=True, exist_ok=True)
    with db.connection_context():
        db.create_tables(TABLES, safe=True)


def open_database():
    db.connect(reuse_if_open=True)


def close_database(error=None):
    if not db.is_closed():
        db.close()
