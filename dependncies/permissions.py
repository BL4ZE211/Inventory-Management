from fastapi import Depends, HTTPException, status
from models.users import UserRole
from oauth import get_current_user

def require_roles(*allowed_roles: UserRole):

    def role_checker(current_user=Depends(get_current_user)):

        if current_user.role not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You don't have permission to access this resource"
            )

        return current_user

    return role_checker

ADMIN_ONLY = require_roles(UserRole.ADMIN)
MANAGERS_ONLY = require_roles(UserRole.MANAGER, UserRole.ADMIN)
STAFF_ACCESS = require_roles(UserRole.STAFF, UserRole.MANAGER, UserRole.ADMIN)