from fastapi import APIRouter, Depends, Query
from typing import Optional
from app.services.robot import get_robot_list
from app.models.robot import RobotListResponse

router = APIRouter(prefix="/api/robot", tags=["机器人管理"])


@router.get("/list", response_model=RobotListResponse)
async def get_robots(
    ps: Optional[int] = Query(None, description="每页记录数，默认返回所有"),
    pn: Optional[int] = Query(1, description="当前页码，默认1"),
    result: dict = Depends(get_robot_list)
):
    return result
