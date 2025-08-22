from fastapi import APIRouter, Header, Query
from app.services.inspection import update_task_result
from app.models.inspection import TaskUpdateRequest, UpdateResponse
from app.services.inspection import get_task_results
from app.models.inspection import PaginatedResultResponse
from typing import Optional


router = APIRouter(prefix="/api/inspectiontaskdelresult", tags=["巡检结果管理"])


@router.get("/list", response_model=PaginatedResultResponse)
async def get_task_result_list(
    ps: Optional[int] = Query(None,
                             ge=1,
                             le=100,
                             description="每页记录数，默认返回所有"),
    pn: Optional[int] = Query(1,
                             ge=1,
                             description="当前页码，默认1")
):
    """获取巡检任务结果分页列表"""
    return await get_task_results(ps, pn)


@router.post("/update",
             response_model=UpdateResponse,
             summary="更新任务处理结果",
             description="更新体位/液位/导管异常处理状态")
async def update_task_result_route(
        request_data: TaskUpdateRequest,  # 自动解析JSON请求体
        content_type: str = Header(..., alias="Content-Type")  # 强制校验Content-Type
):
    """处理任务结果更新请求"""
    # 验证Content-Type
    if content_type != "application/json":
        return {
            "status": 400,
            "msg": "Invalid Content-Type",
            "data": {"id": request_data.task_id}
        }

    return await update_task_result(request_data)
