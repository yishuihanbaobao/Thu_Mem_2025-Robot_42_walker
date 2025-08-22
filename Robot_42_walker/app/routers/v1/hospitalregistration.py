"""
    巡检路由
"""
#import base lib  
from datetime import datetime
from fastapi import APIRouter, Depends, Query, Header

#import hospitalregistration model
from app.models.hospitalregistration import PaginatedHostpitalRegistrationResponse
from app.models.hospitalregistration import HostpitalRegistrationResponseData
from app.models.hospitalregistration import PageInfo
from app.models.hospitalregistration import HostpitalRegistrationGroup
from app.models.hospitalregistration import UpdateResponse
from app.models.hospitalregistration import UpdateResponseData
from app.models.hospitalregistration import HostpitalRegistrationUpdateRequest

#import hospitalregistration services
from app.services.hospitalregistration import get_paginated_hospitalregistration
from app.services.hospitalregistration import update_hospitalregistration
from app.services.hospitalregistration import get_hospitalregistration_flow_info
from app.services.hospitalregistration import HostpitalRegistrationFlowResponse

#improt http base lib 
from fastapi import HTTPException
from typing import Optional

#improt http base lib 
from fastapi import HTTPException
from typing import Optional


router = APIRouter(prefix="/api/hospitalregistration", tags=["入院登记"])

#/api/hospitalregistration/list?ps=5&pn=1 查询入院登记记录API，暂时不支持分页处理
#/api/hospitalregistration/update 创建入院登记记录API


@router.get("/list", response_model=PaginatedHostpitalRegistrationResponse)
async def get_vitalsigns_list(
    ps: Optional[int] = Query(None, description="每页记录数，默认返回所有"),
    pn: Optional[int] = Query(1, description="当前页码，默认1"),
    start_time: Optional[datetime] = Query(None, description="开始时间"),
    end_time: Optional[datetime] = Query(None, description="结束时间"),
    result: dict = Depends(get_paginated_hospitalregistration)
):
    return result


@router.post("/result/update",
             response_model=UpdateResponse,
             summary="更新入院登记信息",
             responses={
                 400: {"description": "无效参数或Content-Type错误"},
                 404: {"description": "入院登记信息不存在"}
             })
async def update_hostpitalregistration_endpoint(
        request: HostpitalRegistrationUpdateRequest,  # 自动解析并验证JSON请求体[1,3](@ref)
        content_type: str = Header(..., alias="Content-Type", include_in_schema=False)
):
    # 强制校验Content-Type[5](@ref)
    if content_type != "application/json":
        raise HTTPException(
            status_code=400,
            detail="Invalid Content-Type. Must be application/json"
        )

    return await update_hospitalregistration(request)


@router.get("/flow/hospitalregistrationinfo", response_model=HostpitalRegistrationFlowResponse)
async def fetch_task_flow(
    id: int = Query(...,  # 必须参数
                   description="入院记录ID",
                   example=10001)
) -> dict:
    """
    获取任务流程详情
    - **id**: 任务唯一标识
    """
    # 参数有效性验证
    if not id :
        raise HTTPException(
            status_code=400,
            detail="入院记录ID不能为空"
        )
    return await get_hospitalregistration_flow_info(id)
