from pydantic import BaseModel, ConfigDict
from datetime import datetime

# --- Token Schemas ---

class Token(BaseModel):
    """Schema for the access token response."""
    access_token: str
    token_type: str


class TokenData(BaseModel):
    """Schema for the data stored within a JWT."""
    email: str | None = None


# --- User Schemas ---

class UserBase(BaseModel):
    """Base schema for User, containing common attributes."""
    email: str


class UserCreate(UserBase):
    """Schema for creating a new user. Requires a password."""
    password: str


class User(UserBase):
    """
    Schema for returning a user from the API.
    This model is used for reading user data, so it omits the password.
    """
    id: int
    automation_enabled: bool
    created_at: datetime

    # Pydantic v2 config to allow creating the model from ORM objects
    model_config = ConfigDict(from_attributes=True)
