
from eshopper import db


class search(db.Model):
    search_string = db.Column(db.String(100), primary_key=True)
