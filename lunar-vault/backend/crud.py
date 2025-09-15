from sqlalchemy.orm import Session

from . import models, schemas, security


def get_user_by_email(db: Session, email: str) -> models.User | None:
    """
    Retrieves a user from the database by their email address.

    :param db: The SQLAlchemy database session.
    :param email: The email address to search for.
    :return: The User object or None if not found.
    """
    return db.query(models.User).filter(models.User.email == email).first()


def create_user(db: Session, user: schemas.UserCreate) -> models.User:
    """
    Creates a new user in the database.

    This function takes the user creation schema, hashes the password,
    creates a new User model instance, and saves it to the database.

    :param db: The SQLAlchemy database session.
    :param user: The Pydantic schema containing the user's details.
    :return: The newly created User SQLAlchemy model instance.
    """
    hashed_password = security.get_password_hash(user.password)
    db_user = models.User(email=user.email, hashed_password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user
