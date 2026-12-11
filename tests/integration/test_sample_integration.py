import pytest
from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()


class UserEntity(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    username = Column(String(50), unique=True, nullable=False)


@pytest.fixture
def db_session():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    session_factory = sessionmaker(bind=engine)
    session = session_factory()
    yield session
    session.close()


@pytest.mark.integration
def test_user_repository_persists_and_queries_entity(db_session) -> None:
    user = UserEntity(username="alice")
    db_session.add(user)
    db_session.commit()

    saved = db_session.query(UserEntity).filter_by(username="alice").first()
    assert saved is not None
    assert saved.username == "alice"
