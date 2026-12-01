from fastapi import APIRouter, Depends , Request
from schema.users import User, login, UserCreated , UpdateUser  ,UpdatePassword
from dependncies.services import get_user_service
from dependncies.permissions import ADMIN_ONLY
from core.rate_limiter import limiter
from oauth import get_current_user
from uuid import UUID


router = APIRouter(prefix="/users", tags=["users"])


@router.post("/register", response_model=UserCreated)
@limiter.limit("5/minute")
def create_user(request : Request ,user: User, service=Depends(get_user_service) , current_user8 = Depends(ADMIN_ONLY)):
    return service.create_user(user)

@router.post("/login")
@limiter.limit("5/minute")
def login_user(request : Request ,user: login, service=Depends(get_user_service)):
    return service.login(user)



@router.get("/", response_model=list[UserCreated])
@limiter.limit("5/minute")
def get_all_users(request : Request ,skip: int = 0, limit: int = 10, current_user=Depends(ADMIN_ONLY), service=Depends(get_user_service)):
    return service.get_all_users(skip=skip, limit=limit)


@router.post("/test")
@limiter.limit("5/minute")
def test_login(request : Request ,user=Depends(get_current_user), service=Depends(get_user_service)):
    return {"message": "user is authenticated", "user details": user}

@router.put("/update/{id}")
@limiter.limit("5/minute")
def update_user_details(request : Request ,id : UUID ,updateUser : UpdateUser , user=Depends(get_current_user), service=Depends(get_user_service)):
    return service.update_user_details(id , updateUser , user )

@router.put("/update_password")
@limiter.limit("5/minute")
def update_user_password(request : Request , updatePassword : UpdatePassword , user = Depends(get_current_user) , service = Depends(get_user_service)):
    return service.update_user_password(updatePassword )
