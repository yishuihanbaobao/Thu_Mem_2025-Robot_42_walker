"""
    巡检路由
"""
from datetime import datetime
from fastapi import APIRouter, Depends, Query, Header
from app.services.inspection import get_inspection_result
from app.services.inspection import get_paginated_tasks
from app.models.inspection import InspectionResponse
from app.models.inspection import PaginatedTaskResponse
from app.services.inspection import update_task_status
from app.models.inspection import DetectTaskUpdateRequest, DetectUpdateResponse
from fastapi import HTTPException
from typing import Optional
from app.services.inspection import get_task_flow_info
from app.models.inspection import TaskFlowResponse

router = APIRouter(prefix="/api/inspectiontask", tags=["巡检管理"])


@router.get("/result/info", response_model=InspectionResponse)
async def get_task_info(
    id: str = Query(..., description="巡检任务ID"),
    result: dict = Depends(get_inspection_result)
):
    return result


@router.get("/list", response_model=PaginatedTaskResponse)
async def get_task_list(
    ps: Optional[int] = Query(None, description="每页记录数，默认返回所有"),
    pn: Optional[int] = Query(1, description="当前页码，默认1"),
    start_time: Optional[datetime] = Query(None, description="开始时间"),
    end_time: Optional[datetime] = Query(None, description="结束时间"),
    result: dict = Depends(get_paginated_tasks)
):
    return result


@router.post("/result/update",
             response_model=DetectUpdateResponse,
             summary="更新任务状态及检查结果",
             responses={
                 400: {"description": "无效参数或Content-Type错误"},
                 404: {"description": "任务不存在"}
             })
async def update_task_endpoint(
        request: DetectTaskUpdateRequest,  # 自动解析并验证JSON请求体[1,3](@ref)
        content_type: str = Header(..., alias="Content-Type", include_in_schema=False)
):
    """更新任务状态和检查图片数据"""
    # 强制校验Content-Type[5](@ref)
    if content_type != "application/json":
        raise HTTPException(
            status_code=400,
            detail="Invalid Content-Type. Must be application/json"
        )

    return await update_task_status(request)


@router.get("/flow/taskinfo", response_model=TaskFlowResponse)
async def fetch_task_flow(
    id: int = Query(...,  # 必须参数
                   description="巡检任务ID",
                   example=10001),
    room_id: str = Query(...,  # 必须参数
                         description="房间号",
                         example="303")
) -> dict:
    """
    获取任务流程详情
    - **id**: 任务唯一标识
    - **room_id**: 目标房间号
    """
    # 参数有效性验证
    if not id or not room_id:
        raise HTTPException(
            status_code=400,
            detail="任务ID和房间号不能为空"
        )
    return await get_task_flow_info(id, room_id)
