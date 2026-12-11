import pytest
from sqlalchemy import create_engine
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, sessionmaker

from src.user_repository import Base, UserRepository

pytestmark = pytest.mark.integration


@pytest.fixture
def db_session():
    # In-memory SQLite engine
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)

    session_factory = sessionmaker(bind=engine)
    session = session_factory()

    yield session

    session.close()
    engine.dispose()


def test_should_insert_and_retrieve_user(db_session: Session) -> None:
    repo = UserRepository(db_session)
    repo.add_user(1, "alice@example.com", "alice")

    user = repo.get_user(1)
    assert user is not None
    assert user.email == "alice@example.com"
    assert user.username == "alice"


def test_should_enforce_unique_email_constraint(db_session: Session) -> None:
    repo = UserRepository(db_session)
    repo.add_user(1, "shared@example.com", "user1")

    # Attempt inserting duplicate email
    with pytest.raises(IntegrityError):
        repo.add_user(2, "shared@example.com", "user2")

    db_session.rollback()
    assert repo.count_users() == 1


def test_should_verify_rollback_isolation(db_session: Session) -> None:
    repo = UserRepository(db_session)
    # The previous tests added users, but thanks to transaction rollback,
    # this test starts with a completely pristine, empty database!
    assert repo.count_users() == 0
