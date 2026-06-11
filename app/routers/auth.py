from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from fastapi.security import OAuth2PasswordRequestForm

from app.dependencies import get_db
from app.schemas.auth_schema import UserRegister
from app.schemas.auth_schema import UserLogin
from app.core.rbac import require_roles
from app.schemas.auth_schema import ChangePassword
from app.dependencies import get_current_user
from app.schemas.auth_schema import ForgotPassword
from app.schemas.auth_schema import ResetPassword
from app.services.auth_service import AuthService

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/register")
def register(
    user: UserRegister,
    db: Session = Depends(get_db)
):
    try:
        new_user = AuthService.register_user(
            db,
            user
        )

        return {
            "message": "User registered successfully",
            "user_id": new_user.id
        }

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

@router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):

    class LoginData:
        pass

    login_data = LoginData()
    login_data.email = form_data.username
    login_data.password = form_data.password

    try:
        return AuthService.login_user(
            db,
            login_data
        )

    except ValueError as e:
        raise HTTPException(
            status_code=401,
            detail=str(e)
        )
    
@router.get("/admin-test")
def admin_test(
    current_user=Depends(
        require_roles([1])
    )
):
    return {
        "message": "Welcome Super Admin"
    }


@router.get("/vendor-test")
def vendor_test(
    current_user=Depends(
        require_roles([2])
    )
):
    return {
        "message": "Welcome Vendor"
    }


@router.get("/customer-test")
def customer_test(
    current_user=Depends(
        require_roles([3])
    )
):
    return {
        "message": "Welcome Customer"
    }

@router.post("/refresh-token")
def refresh_token(
    refresh_token: str
):

    try:
        return AuthService.refresh_access_token(
            refresh_token
        )

    except ValueError as e:
        raise HTTPException(
            status_code=401,
            detail=str(e)
        )
    
@router.post("/change-password")
def change_password(
    password_data: ChangePassword,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    try:

        return AuthService.change_password(
            db,
            current_user.get("sub"),
            password_data.old_password,
            password_data.new_password
        )

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )
    
@router.post("/forgot-password")
def forgot_password(
    forgot_data: ForgotPassword,
    db: Session = Depends(get_db)
):

    try:
        return AuthService.forgot_password(
            db,
            forgot_data.email
        )

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e)
        )
    
@router.post("/reset-password")
def reset_password(
    reset_data: ResetPassword,
    db: Session = Depends(get_db)
):

    try:

        return AuthService.reset_password(
            db,
            reset_data.email,
            reset_data.new_password
        )

    except ValueError as e:

        raise HTTPException(
            status_code=404,
            detail=str(e)
        )