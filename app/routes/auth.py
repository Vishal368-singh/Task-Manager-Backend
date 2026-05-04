from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import timedelta
from app.database import get_db
from app.models import User
from app.schemas import UserCreate, UserResponse, UserLogin
from app.utils.auth import get_password_hash, verify_password, create_access_token, create_refresh_token
from app.utils.response import success_response, error_response
from app.utils.dependencies import get_current_user

router = APIRouter()


@router.post("/signup")
async def signup(user: UserCreate, db: Session = Depends(get_db)):
    """User signup endpoint"""
    # Check if user already exists
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Create new user
    hashed_password = get_password_hash(user.password)
    db_user = User(
        email=user.email,
        password_hash=hashed_password,
        first_name=user.first_name,
        last_name=user.last_name,
        role="member"
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    # Generate tokens
    access_token = create_access_token(data={"sub": db_user.id})
    refresh_token = create_refresh_token(data={"sub": db_user.id})
    
    return success_response({
        "accessToken": access_token,
        "refreshToken": refresh_token,
        "user": UserResponse.from_orm(db_user).dict()
    })


@router.post("/login")
async def login(user_creds: UserLogin, db: Session = Depends(get_db)):
    """User login endpoint"""
    # Find user by email
    db_user = db.query(User).filter(User.email == user_creds.email).first()
    
    if not db_user or not verify_password(user_creds.password, db_user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )
    
    # Generate tokens
    access_token = create_access_token(data={"sub": db_user.id})
    refresh_token = create_refresh_token(data={"sub": db_user.id})
    
    return success_response({
        "accessToken": access_token,
        "refreshToken": refresh_token,
        "user": UserResponse.from_orm(db_user).dict()
    })


@router.get("/me")
async def get_me(current_user: User = Depends(get_current_user)):
    """Get current user information"""
    return success_response(UserResponse.from_orm(current_user).dict())


@router.post("/logout")
async def logout(current_user: User = Depends(get_current_user)):
    """Logout endpoint - client should discard token"""
    return success_response({"message": "Successfully logged out"})


@router.post("/refresh")
async def refresh(current_user: User = Depends(get_current_user)):
    """Refresh access token"""
    access_token = create_access_token(data={"sub": current_user.id})
    return success_response({
        "accessToken": access_token
    })
