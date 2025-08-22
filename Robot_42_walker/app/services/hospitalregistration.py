"""
    入院信息服务
"""
import random
from fastapi import HTTPException
from datetime import datetime, timedelta
from typing import Dict, List, Optional
from app.models.hospitalregistration import (
    HostpitalRegistration,
    PaginatedHostpitalRegistrationResponse,
    HostpitalRegistrationUpdateRequest,
    HostpitalRegistrationFlowResponse,
    HostpitalRegistrationResponseData,
    UpdateResponse,
    UpdateResponseData,
    PageInfo,
    HostpitalRegistrationGroup
)


first_zh = ['伟', '芳', '娜', '秀英', '敏', '强', '磊', '静', '丽']
last_zh = ['张', '李', '王', '刘', '陈', '林', '黄', '赵']
names = []
for _ in range(30):
    names.append(random.choice(last_zh) + random.choice(first_zh))

async def get_paginated_hospitalregistration(
        ps: Optional[int] = None,
        pn: int = 1,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None
) -> PaginatedHostpitalRegistrationResponse:
    # 1. 数据库查询逻辑（实际项目替换此部分）
    # 示例：db.query(InspectionTask).filter(...).order_by(...)
    mock_hostpitalregistration = generate_mock_hostpitalregistration()
    # 2. 时间范围过滤
    filtered_hostpitalregistration = filter_by_time(mock_hostpitalregistration, start_time, end_time)
    # 3. 分页处理
    paginated_data, page_info = paginate_results(filtered_hostpitalregistration, ps, pn)
    # 4. 构建响应
    return PaginatedHostpitalRegistrationResponse(
        data=HostpitalRegistrationResponseData(
            list=HostpitalRegistrationGroup.parse_obj(paginated_data),
            page=page_info
        )
    )

def paginate_results(
        groups: List[HostpitalRegistration],
        page_size: Optional[int],
        current_page: int
) -> (List[HostpitalRegistration], PageInfo):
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


def generate_mock_hostpitalregistration() -> List[HostpitalRegistration]:
    """生成符合接口要求的模拟任务数据"""
    hostpitalregistration_list = []
    for i in range(20):
        hostpitalregistration_list.append(
            HostpitalRegistration(
                id= random.randint(1, 10000000),
                hospital_registration_type="入院登记",
                respiration_condition="正常",
                information_source_other="其他",
                drainage_tube_unobstructed1="否",
                drainage_tube_unobstructed2="否",
                patient_name=random.choice(names),
                age=random.randint(18, 90),
                gender=random.choice(['男', '女']),
                hospital_number=str(i+1),
                admission_date=datetime.now()-timedelta(days=random.randint(1, 7)),
                admission_diagnosis="肺炎",
                admission_method=["门诊"],
                contact_person=random.choice(names),
                contact_phone="13800000000",
                body_temperature=36.5,
                heart_rate=random.randint(100, 200),
                respiratory_rate=random.randint(10,100),
                blood_pressure_systolic=random.randint(10,150),
                blood_pressure_diastolic=random.randint(80,100),
                weight=random.randint(50,100),
                language_proficiency="普通话",
                language_other="其他",
                consciousness="清醒",
                consciousness_other="无",
                skin_condition="正常",
                skin_other="无",
                pressure_injury_site1="右侧腋窝",
                pressure_injury_area1=random.randint(10,20),
                pressure_injury_site2="左侧腋窝",
                pressure_injury_area2=random.randint(10,20),
                pressure_injury_site3="无",
                pressure_injury_area3=0,
                injury_site="无",
                injury_area=0,
                self_care_ability="能",
                barthel_index=1,
                sleep_condition="好",
                sleep_other="无",
                smoking="不吸烟",
                drinking="不喝酒",
                urination="正常",
                urination_other="无",
                defecation="正常",
                defecation_other="无",
                vomiting="无",
                vein_condition="正常",
                vein_type1="无",
                vein_fixed1="是",
                vein_unobstructed1="否",
                vein_other1="无",
                vein_type2="无",
                vein_fixed2="是",
                vein_unobstructed2="否",
                vein_other2="无",
                drainage_tube_type1="无",
                drainage_tube_fixed1="是",
                drainage_tube_property1="无",
                drainage_tube_volume1=0,
                drainage_tube_type2="无",
                drainage_tube_fixed2="是",
                drainage_tube_property2="无",
                drainage_tube_volume2=0,
                allergy_history="无",
                allergy_drug="无",
                allergy_food="无",
                other_allergy="无",
                weight_change_3m=0,
                weight_loss="无",
                weight_change_6m=0,
                weight_loss_6m="无",
                diet_intake_1w="无",
                doctor_notification="无",
                admission_education="无",
                first_nursing_record="无",
                nursing_level="无",
                information_source="无",
                nurse_signature="无",
                nurse_signature_time=datetime.now(),
                assessment_time=datetime.now(),
                health_guidance="无",
                instruction_content="无",
                medication_guidance="无",
                diet_guidance="无",
                barthel_index_score=1,
                remarks="无",
                record_time=datetime.now()  
            )
        )
    return hostpitalregistration_list
def filter_by_time(hostpitalregistration, start_time, end_time):
    # 时间范围过滤实现
    if start_time and end_time:
        vitalsigns = [t for t in vitalsigns if start_time <= t.record_time <= end_time]
    return hostpitalregistration  # 时间过滤逻辑

async def update_hospitalregistration(request: HostpitalRegistrationUpdateRequest) -> Dict:
    """处理入院信息更新逻辑（生产环境替换为数据库操作）"""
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


async def get_hospitalregistration_flow_info(hostpitalregistration_id: int) -> dict:
    """获取入院信息（模拟实现）"""
    # 1. 生成模拟数据
    hostpitalregistration_list = []
    for i in range(1):
        hostpitalregistration_list.append(
            HostpitalRegistration(
                id=hostpitalregistration_id,
                hospital_registration_type="入院登记",
                respiration_condition="正常",
                information_source_other="其他",
                drainage_tube_unobstructed1="否",
                drainage_tube_unobstructed2="否",
                patient_name=random.choice(names),
                age=random.randint(18, 90),
                gender=random.choice(['男', '女']),
                hospital_number=str(i+1),
                admission_date=datetime.now()-timedelta(days=random.randint(1, 7)),
                admission_diagnosis="肺炎",
                admission_method=["门诊"],
                contact_person=random.choice(names),
                contact_phone="13800000000",
                body_temperature=36.5,
                heart_rate=random.randint(100,200),
                respiratory_rate=random.randint(10,20),
                blood_pressure_systolic=random.randint(100,150),
                blood_pressure_diastolic=random.randint(80,100),
                weight=random.randint(50,70),
                language_proficiency="普通话",
                language_other="其他",
                consciousness="清醒",
                consciousness_other="无",
                respiration_other="无",
                skin_condition="正常",
                skin_other="无",
                pressure_injury_site1="右侧腋窝",
                pressure_injury_area1=10,
                pressure_injury_site2="左侧腋窝",
                pressure_injury_area2=10,
                pressure_injury_site3="无",
                pressure_injury_area3=0,
                injury_site="无",
                injury_area=0,
                self_care_ability="能",
                barthel_index=1,
                sleep_condition="好",
                sleep_other="无",
                smoking="不吸烟",
                drinking="不喝酒",
                urination="正常",
                urination_other="无",
                defecation="正常",
                defecation_other="无",
                vomiting="无",
                vein_condition="正常",
                vein_type1="无",
                vein_fixed1="是",
                vein_unobstructed1="否",
                vein_other1="无",
                vein_type2="无",
                vein_fixed2="是",
                vein_unobstructed2="否",
                vein_other2="无",
                drainage_tube_type1="无",
                drainage_tube_fixed1="是",
                drainage_tube_property1="无",
                drainage_tube_volume1=0,
                drainage_tube_type2="无",
                drainage_tube_fixed2="是",
                drainage_tube_property2="无",
                drainage_tube_volume2=0,
                allergy_history="无",
                allergy_drug="无",
                allergy_food="无",
                other_allergy="无",
                weight_change_3m=0,
                weight_loss="无",
                weight_change_6m=0,
                weight_loss_6m="无",
                diet_intake_1w="无",
                doctor_notification="无",
                admission_education="无",
                first_nursing_record="无",
                nursing_level="无",
                information_source="无",
                nurse_signature="无",
                nurse_signature_time=datetime.now(),
                assessment_time=datetime.now(),
                health_guidance="无",
                instruction_content="无",
                medication_guidance="无",
                diet_guidance="无",
                barthel_index_score=1,
                remarks="无",
                record_time=datetime.now() 
            )
        )

    # 2. 构建响应
    return HostpitalRegistrationFlowResponse(data=hostpitalregistration_list).dict()
