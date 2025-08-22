"""
    生命体征服务
"""
import random
from fastapi import HTTPException
from datetime import datetime, timedelta
from typing import Dict, List, Optional
from app.models.vitalsigns import (
    VitalSigns,
    PaginatedVitalsignsResponse,
    UpdateResponse,
    UpdateResponseData,
    VitalsignsUpdateRequest,
    PaginatedVitalsignsResponseData,
    PageInfo,
    VitalSignsGroup,
    VitalSignsFlowResponse
)


first_zh = ['伟', '芳', '娜', '秀英', '敏', '强', '磊', '静', '丽']
last_zh = ['张', '李', '王', '刘', '陈', '林', '黄', '赵']
names = []
for _ in range(30):
    names.append(random.choice(last_zh) + random.choice(first_zh))

async def get_paginated_vitalsigns(
        ps: Optional[int] = None,
        pn: int = 1,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None
) -> PaginatedVitalsignsResponse:

    # 1. 数据库查询逻辑（实际项目替换此部分）
    # 示例：db.query(InspectionTask).filter(...).order_by(...)
    mock_vitalsigns = generate_mock_vitalsigns()

    # 2. 时间范围过滤
    filtered_vitalsigns = filter_by_time(mock_vitalsigns, start_time, end_time)

    # 3. 分页处理
    paginated_data, page_info = paginate_results(filtered_vitalsigns, ps, pn)

    # 4. 构建响应
    return PaginatedVitalsignsResponse(
        data=PaginatedVitalsignsResponseData(
            list=VitalSignsGroup.parse_obj(paginated_data),
            page=page_info
        )
    )

def paginate_results(
        groups: List[VitalSigns],
        page_size: Optional[int],
        current_page: int
) -> (List[VitalSigns], PageInfo):
    """分页处理逻辑"""

    # 实际项目需根据数据库分页优化
    total_count = len(groups) 

    # 不分页情况
    if not page_size:
        return groups, PageInfo(
            totalPage=1,
            totalCount=total_count,
            currentPage=1,
            pageSize=total_count
        )
    #传入pagesize和current_page非法，默认返回所有数据
    if page_size < 0 or current_page <= 0:
        return groups, PageInfo(
            totalPage=1,
            totalCount=total_count,
            currentPage=1,
            pageSize=total_count
        )

     # 计算分页
    total_pages = (total_count + page_size - 1) // page_size

    # 获取当前页数据
    start_idx = (current_page - 1) * page_size
    end_idx = start_idx + page_size
    paginated_groups =  groups[start_idx:end_idx]

    return paginated_groups, PageInfo(
        totalPage=total_pages,
        totalCount=total_count,
        currentPage=current_page,
        pageSize=page_size
    )


def generate_mock_vitalsigns() -> List[VitalSigns]:
    """生成符合接口要求的模拟任务数据"""
    vitalsigns_list = []
    for i in range(20):
        vitalsigns_list.append(
            VitalSigns(
                id=i,
                body_temperature=float(f"{random.uniform(36.0, 42.0):.2f}"),
                heart_rate=random.randint(60, 200),
                systolic_pressure=random.randint(100, 140),
                diastolic_pressure=random.randint(60, 180),
                blood_sugar=float(f"{random.uniform(6.0, 10.0):.2f}"),
                intake_time=datetime.now(),
                intake_name=random.choice(['水', '牛奶', '果汁']),
                intake_value=float(f"{random.uniform(0.0, 100.0):.2f}"),
                output_time=datetime.now(),
                output_name=random.choice(['尿', '呕吐物']),
                output_value=float(f"{random.uniform(0.0, 100.0):.2f}"),    
                nurse_signature=random.choice(names),
                record_time=datetime.now(),
            )
        )
    
    return vitalsigns_list


def filter_by_time(vitalsigns, start_time, end_time):
    # 时间范围过滤实现
    if start_time and end_time:
        vitalsigns = [t for t in vitalsigns if start_time <= t.record_time <= end_time]
    return vitalsigns  # 时间过滤逻辑



async def update_vital_signs(request: VitalsignsUpdateRequest) -> Dict:
    """处理任务更新逻辑（生产环境替换为数据库操作）"""

    # class VitalsignsUpdateRequest(BaseModel):
    # """更新请求体模型"""
    # id: Optional[int] = None
    # vital_signs_collection: str
    # body_temperature: float
    # heart_rate: int
    # systolic_pressure: int
    # diastolic_pressure: int
    # blood_sugar: float
    # intake_time: Optional[datetime] = None
    # intake_name: str
    # intake_value: float
    # output_time: Optional[datetime] = None
    # output_name: str
    # output_value: float
    # nurse_signature: str
    # record_time: Optional[datetime] = None
    

    if not request.id:
        #insert into vitalsigns(...)
        request.id = random.randint(1, 10000000)
        return {
            "status": 0,
            "msg": "success",
            "data": {"id": request.id}
        }

    else:
        #update vitalsigns set ... where id = ?
        return {
            "status": 0,
            "msg": "success",
            "data": {"id": request.id}
        }

    # # 1. 验证处理状态值 (0-3)
    # valid_states = {0, 1, 2, 3}
    # if (request.body_position_exception_handle not in valid_states or
    #     request.liquid_level_exception_handle not in valid_states or
    #     request.catheter_dislocation_exception_handle not in valid_states):
    #     return {
    #         "status": 400,
    #         "msg": "Invalid state value (must be 0-3)",
    #         "data": {"id": request.task_id}
    #     }

    # # 2. 模拟更新操作（实际项目替换为DB更新）
    # print(f"更新任务 {request.task_id}:")
    # print(f"体位状态 -> {request.body_position_exception_handle}")
    # print(f"液位状态 -> {request.liquid_level_exception_handle}")
    # print(f"导管状态 -> {request.catheter_dislocation_exception_handle}")

    # # 3. 返回成功响应
    # return {
    #     "status": 0,
    #     "msg": "success",
    #     "data": {"id": request.task_id}
    # }


async def get_vitalsigns_flow_info(vital_id: int) -> dict:
    """获取任务流程数据（模拟实现）"""
    # 1. 生成模拟数据
    vitalsigns_list = []
    for i in range(1):
        vitalsigns_list.append(
            VitalSigns(
                id=vital_id,
                body_temperature=float(f"{random.uniform(36.0, 42.0):.2f}"),
                heart_rate=random.randint(60, 200),
                systolic_pressure=random.randint(100, 140),
                diastolic_pressure=random.randint(60, 180),
                blood_sugar=float(f"{random.uniform(6.0, 10.0):.2f}"),
                intake_time=datetime.now(),
                intake_name=random.choice(['水', '牛奶', '果汁']),
                intake_value=float(f"{random.uniform(0.0, 100.0):.2f}"),
                output_time=datetime.now(),
                output_name=random.choice(['尿', '呕吐物']),
                output_value=float(f"{random.uniform(0.0, 100.0):.2f}"),    
                nurse_signature=random.choice(names),
                record_time=datetime.now(),
            )
        )

    # 2. 构建响应
    return VitalSignsFlowResponse(data=vitalsigns_list).dict()
