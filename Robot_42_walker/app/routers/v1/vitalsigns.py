"""
    巡检路由
"""
#import base lib  
from datetime import datetime
from fastapi import APIRouter, Depends, Query, Header

#import vitalsigns services

#import vitalsigns model
from app.models.vitalsigns import PaginatedVitalsignsResponse
from app.models.vitalsigns import PaginatedVitalsignsResponseData
from app.models.vitalsigns import VitalSigns
from app.models.vitalsigns import VitalsignsUpdateRequest
from app.models.vitalsigns import UpdateResponse
from app.models.vitalsigns import UpdateResponseData
from app.models.vitalsigns import VitalSignsFlowResponse

#import vitalsigns services
from app.services.vitalsigns import get_paginated_vitalsigns
from app.services.vitalsigns import update_vital_signs
from app.services.vitalsigns import get_vitalsigns_flow_info


#improt http base lib 
from fastapi import HTTPException
from typing import Optional

router = APIRouter(prefix="/api/vitalsigns", tags=["生命体征"])

@router.get("/list", response_model=PaginatedVitalsignsResponse)
async def get_vitalsigns_list(
    ps: Optional[int] = Query(None, description="每页记录数，默认返回所有"),
    pn: Optional[int] = Query(1, description="当前页码，默认1"),
    start_time: Optional[datetime] = Query(None, description="开始时间"),
    end_time: Optional[datetime] = Query(None, description="结束时间"),
    result: dict = Depends(get_paginated_vitalsigns)
):
    return result


@router.post("/result/update",
             response_model=UpdateResponse,
             summary="更新生命体征数据",
             responses={
                 400: {"description": "无效参数或Content-Type错误"},
                 404: {"description": "记录不存在"}
             })
async def update_vital_endpoint(
        request: VitalsignsUpdateRequest,  # 自动解析并验证JSON请求体[1,3](@ref)
        content_type: str = Header(..., alias="Content-Type", include_in_schema=False)
):
    """更新生命体征数据"""
    # 强制校验Content-Type[5](@ref)
    if content_type != "application/json":
        raise HTTPException(
            status_code=400,
            detail="Invalid Content-Type. Must be application/json"
        )

    return await update_vital_signs(request)


@router.get("/flow/vitalsignsinfo", response_model=VitalSignsFlowResponse)
async def fetch_task_flow(
    id: int = Query(...,  # 必须参数
                   description="生命体征记录ID",
                   example=10001)
) -> dict:
    """
    获取生命体征详情
    - **id**: 记录唯一标识
    """
    # 参数有效性验证
    if not id :
        raise HTTPException(
            status_code=400,
            detail="生命体征记录ID不能为空"
        )
    return await get_vitalsigns_flow_info(id)
