from models.scrap_item import ScrapItem
from models import db

class ScrapService:
    @staticmethod
    def add_scrap(data):
        item = ScrapItem(**data)
        db.session.add(item)
        db.session.commit()
        return item

    @staticmethod
    def list_available():
        return ScrapItem.query.filter_by(status='available').all()

    @staticmethod
    def sell_item(item_id, buyer):
        item = ScrapItem.query.get(item_id)
        if item and item.status == 'available':
            item.status = 'sold'
            item.buyer = buyer
            db.session.commit()
            return item
        return None