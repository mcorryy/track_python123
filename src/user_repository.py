from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import DeclarativeBase, Session


class Base(DeclarativeBase):
    pass


class UserModel(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True, nullable=False)
    username = Column(String, nullable=False)


class UserRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add_user(self, user_id: int, email: str, username: str) -> None:
        user = UserModel(id=user_id, email=email, username=username)
        self.session.add(user)
        self.session.commit()

    def get_user(self, user_id: int) -> UserModel | None:
        return self.session.query(UserModel).filter_by(id=user_id).first()

    def count_users(self) -> int:
        return self.session.query(UserModel).count()
