from models.user import User
from models import db
from utils.token_utils import generate_token

class AuthService:
    @staticmethod
    def register(username, password):
        if User.query.filter_by(username=username).first():
            return None
        user = User(username=username)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        return user

    @staticmethod
    def login(username, password):
        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            return generate_token(user.id)
        return None