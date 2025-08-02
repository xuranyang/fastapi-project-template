from fastapi import APIRouter

from app.schemas.resp import Success, Fail
from app.services.user_service import user_service, DeptInfo, UserInfo

router = APIRouter(
    prefix="/user",
    tags=["user"],
    # dependencies=[Depends(get_token_header)],
    responses={404: {"description": "Not found"}},
)


@router.get("/info")
async def user_info(user_id: str):
    # data = {"user_name": f"user_{user_id}"}
    data: UserInfo = await user_service.get_user_info(user_id)
    # return {
    #     "code": 200,
    #     "msg": "ok",
    #     "data": data
    # }
    return Success(data=data)


@router.get("/dept")
async def dept_info(dept_id: str):
    try:
        data: DeptInfo = await user_service.get_dept_info(dept_id)
        return Success(data=data)
    except Exception as e:
        return Fail(message=str(e))
