"""
    巡检数据模型
"""
from pydantic import BaseModel
from pydantic import RootModel
from datetime import datetime
from typing import Dict, List, Optional
from pydantic import Field, conint


class InspectionItem(BaseModel):
    id: str
    inspection_task_status: str
    area_name: str
    floor_number: str
    room_number: str
    bed_number: str
    body_position_status: str
    liquid_level_status: str
    catheter_dislocation_status: str


class InspectionResponse(BaseModel):
    status: int = 0
    msg: str = "成功"
    data: Dict 


class InspectionTask(BaseModel):
    task_round: str
    task_id: str
    task_status: str
    task_mode: str
    task_type: str
    floor_number: str
    room_number: str
    bed_number: str
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None


class InspectionTaskGroup(RootModel):  # 继承 RootModel
    # 按轮次分组的任务列表
    root: Dict[str, List[InspectionTask]]          # 字段名改为 root（小写）


class PageInfo(BaseModel):
    totalPage: int
    totalCount: int
    currentPage: int
    pageSize: int


class PaginatedTaskResponseData(BaseModel):
    list: InspectionTaskGroup
    page: PageInfo


class PaginatedTaskResponse(BaseModel):
    status: int = 0
    msg: str = "成功"
    data: PaginatedTaskResponseData


class TaskResultItem(BaseModel):
    id: int
    inspection_task_status: str
    area_name: str
    floor_number: str
    room_number: str
    bed_number: str
    patient_name: str
    body_position_exception_handle: int  # 0正常 1异常待处理 2异常已处理 3误报
    liquid_level_exception_handle: int
    catheter_dislocation_status: int
    body_position_description: str
    liquid_level_description: str
    catheter_dislocation_description: str


class PaginatedResultResponse(BaseModel):
    status: int = 0
    msg: str = "success"
    data: List[TaskResultItem]  # 直接返回列表结构

    class Config:
        json_schema_extra = {
            "example": {
                "status": 0,
                "msg": "success",
                "data": [{...}]  # 示例数据结构
            }
        }


class TaskUpdateRequest(BaseModel):
    """更新请求体模型"""
    task_id: int
    body_position_exception_handle: int  # 0正常 1待处理 2已处理 3误报
    liquid_level_exception_handle: int
    catheter_dislocation_exception_handle: int


class UpdateResponseData(BaseModel):
    """响应数据模型"""
    id: int


class UpdateResponse(BaseModel):
    """标准响应结构"""
    status: int = 0
    msg: str = "success"
    data: UpdateResponseData


class DetectTaskUpdateRequest(BaseModel):
    task_id: int = Field(..., description="巡检任务ID")
    task_status: conint(ge=0, le=5) = Field(  # 限制0-5范围[1](@ref)
        ...,
        description="任务状态: 0调度中,1巡检中,2完成,3暂停,4取消,5失败"
    )
    body_position_photos: Optional[List[str]] = Field(
        None, description="体位检查图片URL列表"
    )
    liquid_level_photos: Optional[List[str]] = Field(
        None, description="液位检查图片URL列表"
    )
    catheter_dislocation_photos: Optional[List[str]] = Field(
        None, description="防导管检查图片URL列表"
    )


class DetectUpdateResponseData(BaseModel):
    id: int = Field(..., example=111000078)


class DetectUpdateResponse(BaseModel):
    status: int = Field(0, example=0)
    msg: str = Field("success", example="success")
    data: DetectUpdateResponseData


class TaskFlowItem(BaseModel):
    id: int
    inspection_task_status: str
    area_name: str
    floor_number: str
    room_number: str
    bed_number: str
    body_position_status: int  # 0正常 1异常
    liquid_level_status: int
    catheter_dislocation_status: int
    body_position_updated_at: datetime
    liquid_level_updated_at: datetime
    catheter_dislocation_updated_at: datetime
    last_updated_at: datetime


class TaskFlowResponse(BaseModel):
    status: int = 0
    msg: str = "success"
    data: List[TaskFlowItem]  # 直接返回列表结构
