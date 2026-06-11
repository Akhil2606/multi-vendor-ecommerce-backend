from sqlalchemy.orm import Session

from app.repository.auth_repository import AuthRepository
from app.core.security import hash_password
from app.services.audit_service import AuditService


class AuthService:

    @staticmethod
    def register_user(
        db: Session,
        user_data
    ):

        existing_user = AuthRepository.get_user_by_email(
            db,
            user_data.email
        )

        if existing_user:
            raise ValueError(
                "Email already registered"
            )

        user_dict = user_data.model_dump()

        user_dict["password"] = hash_password(
            user_dict["password"]
        )

        return AuthRepository.create_user(
            db,
            user_dict
        )

    @staticmethod
    def login_user(
        db: Session,
        login_data
    ):

        user = AuthRepository.get_user_by_email(
            db,
            login_data.email
        )

        if not user:
            raise ValueError(
                "Invalid email or password"
            )

        from app.core.security import (
            verify_password,
            create_access_token,
            create_refresh_token
        )

        if not verify_password(
            login_data.password,
            user.password
        ):
            raise ValueError(
                "Invalid email or password"
            )

        access_token = create_access_token(
            {
                "sub": user.email,
                "user_id": user.id,
                "role_id": user.role_id
            }
        )

        refresh_token = create_refresh_token(
            {
                "sub": user.email
            }
        )

        AuditService.create_log(
            db=db,
            user_id=user.id,
            action="LOGIN",
            description="User logged in successfully"
        )

        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "bearer"
        }

    @staticmethod
    def refresh_access_token(
        refresh_token: str
    ):

        from app.core.security import (
            verify_token,
            create_access_token
        )

        payload = verify_token(
            refresh_token
        )

        if not payload:
            raise ValueError(
                "Invalid refresh token"
            )

        email = payload.get("sub")

        if not email:
            raise ValueError(
                "Invalid refresh token"
            )

        access_token = create_access_token(
            {
                "sub": email
            }
        )

        return {
            "access_token": access_token,
            "token_type": "bearer"
        }

    @staticmethod
    def change_password(
        db: Session,
        email: str,
        old_password: str,
        new_password: str
    ):

        from app.core.security import (
            verify_password,
            hash_password
        )

        user = AuthRepository.get_user_by_email(
            db,
            email
        )

        if not user:
            raise ValueError(
                "User not found"
            )

        if not verify_password(
            old_password,
            user.password
        ):
            raise ValueError(
                "Old password is incorrect"
            )

        hashed_password = hash_password(
            new_password
        )

        AuthRepository.update_password(
            db,
            user,
            hashed_password
        )

        return {
            "message": "Password changed successfully"
        }

    @staticmethod
    def forgot_password(
        db: Session,
        email: str
    ):

        user = AuthRepository.get_user_by_email(
            db,
            email
        )

        if not user:
            raise ValueError(
                "User not found"
            )

        return {
            "message": "Password reset request accepted"
        }

    @staticmethod
    def reset_password(
        db: Session,
        email: str,
        new_password: str
    ):

        from app.core.security import hash_password

        user = AuthRepository.get_user_by_email(
            db,
            email
        )

        if not user:
            raise ValueError(
                "User not found"
            )

        hashed_password = hash_password(
            new_password
        )

        AuthRepository.update_password(
            db,
            user,
            hashed_password
        )

        return {
            "message": "Password reset successfully"
        }