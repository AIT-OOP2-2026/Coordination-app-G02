from datetime import datetime

from peewee import (
    AutoField,
    BlobField,
    BooleanField,
    CharField,
    CompositeKey,
    DateField,
    DateTimeField,
    FloatField,
    ForeignKeyField,
    IntegerField,
    Model,
    TextField,
)

from .db import db


class BaseModel(Model):
    class Meta:
        database = db


# 服
class Item(BaseModel):
    id = AutoField()
    image_file = CharField()                    # 写真のファイル名（本体はdata/images）
    category = CharField()                      # tops / bottoms / outer / shoes
    color_hex = CharField()                     # 例：#1F2A44
    seasons = CharField()                       # 例：spring,autumn
    mood_scores = TextField(default='{}')       # 4つの場面への近さ（JSON）
    embedding = BlobField(null=True)            # AIの特徴。手入力で登録した服は空
    last_worn = DateField(null=True)            # 最後に着た日
    is_deleted = BooleanField(default=False)    # 行は消さず、削除済みの印を付ける

    class Meta:
        table_name = 'item'


# 1回の相談
class Consultation(BaseModel):
    id = AutoField()
    scene = CharField()                         # 選んだ場面
    temperature = IntegerField()                # 入力した気温
    advice = TextField(null=True)               # 足りない服の提案
    created_at = DateTimeField(default=datetime.now)

    class Meta:
        table_name = 'consultation'


# 提案したコーデ（1回の相談につき最大3件）
class Outfit(BaseModel):
    id = AutoField()
    consultation = ForeignKeyField(Consultation, backref='outfits')
    score = FloatField()                        # 似合い度（0〜1）
    reason = TextField()                        # 理由の文
    liked = BooleanField(null=True)             # 好き / 微妙 / 未評価（空）
    is_favorite = BooleanField(default=False)   # お気に入りか

    class Meta:
        table_name = 'outfit'


# コーデと服の対応
class OutfitItem(BaseModel):
    outfit = ForeignKeyField(Outfit, backref='outfit_items')
    item = ForeignKeyField(Item, backref='outfit_items')

    class Meta:
        table_name = 'outfit_item'
        primary_key = CompositeKey('outfit', 'item')
