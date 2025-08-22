"""
    机器人数据模型
"""
from datetime import datetime
from pydantic import BaseModel
from typing import Optional


class RobotItem(BaseModel):
    robot_id: str
    task_id: str
    code: str
    model: str
    status: str
    start_time: Optional[datetime] = None
    last_update_time: datetime


class PageInfo(BaseModel):
    totalPage: int
    totalCount: int
    currentPage: int
    pageSize: int


class RobotListResponse(BaseModel):
    status: int = 0
    msg: str = "成功"
    data: dict
