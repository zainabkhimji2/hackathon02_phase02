from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from datetime import timedelta
from pydantic import BaseModel
from schemas.user import UserCreate, UserRead
from schemas.auth import UserResponse
from models import User, UserBase
from database.session import get_session_dependency
from auth.jwt_handler import create_access_token
from dependencies.auth import get_current_user
from sqlmodel import Session, select
from passlib.context import CryptContext
import bcrypt

router = APIRouter()

# Initialize password hashing context with argon2 (more reliable than bcrypt)
pwd_context = CryptContext(
    schemes=["argon2"],
    deprecated="auto"
)

# Force argon2 backend initialization to avoid runtime errors
try:
    pwd_context.hash("test")
except:
    pass  # This forces initialization of argon2 backend


def verify_password(plain_password, hashed_password):
    # Argon2 has a 128 character limit, but it's much more permissive than bcrypt
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password):
    # Using Argon2 for password hashing (more secure and reliable than bcrypt)
    return pwd_context.hash(password)


@router.post("/register")
def register(user: UserCreate, session: Session = Depends(get_session_dependency)):
    # Check if user already exists
    existing_user = session.exec(select(User).where(User.email == user.email)).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )

    # Check if username already exists
    existing_username = session.exec(select(User).where(User.username == user.username)).first()
    if existing_username:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already taken"
        )

    # Create new user
    hashed_password = get_password_hash(user.password)
    db_user = User(
        email=user.email,
        username=user.username,
        hashed_password=hashed_password
    )
    session.add(db_user)
    session.commit()
    session.refresh(db_user)

    # Auto-login: create access token for the newly registered user
    access_token_expires = timedelta(minutes=30)
    access_token = create_access_token(
        data={"sub": str(db_user.id)}, expires_delta=access_token_expires
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": UserResponse(
            id=db_user.id,
            email=db_user.email,
            username=db_user.username,
            is_active=db_user.is_active
        )
    }


class LoginRequest(BaseModel):
    email: str
    password: str


@router.post("/login")
def login(credentials: LoginRequest, session: Session = Depends(get_session_dependency)):
    # Find user by email or username
    statement = select(User).where((User.email == credentials.email) | (User.username == credentials.email))
    user = session.exec(statement).first()

    if not user or not verify_password(credentials.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email/username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token_expires = timedelta(minutes=30)
    access_token = create_access_token(
        data={"sub": str(user.id)}, expires_delta=access_token_expires
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": UserRead(
            id=user.id,
            email=user.email,
            username=user.username,
            is_active=user.is_active,
            created_at=user.created_at,
            updated_at=user.updated_at
        )
    }


@router.get("/me", response_model=UserRead)
def read_users_me(current_user: User = Depends(get_current_user)):
    return current_user