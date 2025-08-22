"""
    巡检服务
"""
import random
from app.models.inspection import InspectionItem
from app.models.inspection import TaskResultItem, PaginatedResultResponse
from app.models.inspection import TaskUpdateRequest, UpdateResponse
from app.models.inspection import DetectTaskUpdateRequest, DetectUpdateResponse
from app.models.inspection import TaskFlowItem, TaskFlowResponse
from fastapi import HTTPException
from datetime import datetime, timedelta
from typing import Dict, List, Optional
from app.models.inspection import (
    InspectionTask,
    InspectionTaskGroup,
    PageInfo,
    PaginatedTaskResponseData,
    PaginatedTaskResponse
)


inspection_task_status_list = ["已完成", "前往病房", "输液即将结束", "输液完成", "无法进入房间", "等待中", "病房无需巡视", "病房异常"]
areas = ["ICU病房", "普通病房", "隔离病房"]
first_zh = ['伟', '芳', '娜', '秀英', '敏', '强', '磊', '静', '丽']
last_zh = ['张', '李', '王', '刘', '陈', '林', '黄', '赵']
names = []
for _ in range(30):
    names.append(random.choice(last_zh) + random.choice(first_zh))
handle_states = [0, 1, 2, 3]  # 处理状态枚举值


async def get_inspection_result(id: str) -> dict:
    # 实际项目中替换为数据库查询或外部服务调用
    return {
        "status": 0,
        "msg": "成功",
        "data": {
            "list": [
                InspectionItem(
                    id=id,
                    inspection_task_status=random.choice(inspection_task_status_list),
                    area_name="病房",
                    floor_number="8",
                    room_number="301",
                    bed_number="01",
                    body_position_status="0",
                    liquid_level_status="0",
                    catheter_dislocation_status="0"
                ).dict()
            ]
        }
    }


async def get_paginated_tasks(
        ps: Optional[int] = None,
        pn: int = 1,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None
) -> PaginatedTaskResponse:
    # 1. 数据库查询逻辑（实际项目替换此部分）
    # 示例：db.query(InspectionTask).filter(...).order_by(...)
    mock_tasks = generate_mock_tasks()

    # 2. 时间范围过滤
    filtered_tasks = filter_by_time(mock_tasks, start_time, end_time)

    # 3. 按任务轮次分组
    grouped_tasks = group_by_round(filtered_tasks)

    # 4. 每组任务排序（房间号→床位号降序）
    sorted_groups = sort_task_groups(grouped_tasks)

    # 5. 分页处理
    paginated_data, page_info = paginate_results(sorted_groups, ps, pn)

    # 6. 构建响应
    return PaginatedTaskResponse(
        data=PaginatedTaskResponseData(
            list=InspectionTaskGroup.parse_obj(paginated_data),
            page=page_info
        )
    )


def group_by_round(tasks: List[InspectionTask]) -> Dict[str, List[InspectionTask]]:
    """按任务轮次分组"""
    groups = {}
    for task in tasks:
        round_key = task.task_round
        if round_key not in groups:
            groups[round_key] = []
        groups[round_key].append(task)
    return groups


def sort_task_groups(groups: Dict[str, List[InspectionTask]]) -> Dict[str, List[InspectionTask]]:
    """每组按房间号→床位号降序排序"""
    for round_key, tasks in groups.items():
        groups[round_key] = sorted(
            tasks,
            key=lambda x: (x.room_number, x.bed_number),
            reverse=True
        )
    return groups


def paginate_results(
        groups: Dict[str, List[InspectionTask]],
        page_size: Optional[int],
        current_page: int
) -> (Dict[str, List[InspectionTask]], PageInfo):
    """分页处理逻辑"""
    # 实际项目需根据数据库分页优化
    all_rounds = list(groups.keys())
    total_count = sum(len(tasks) for tasks in groups.values())

    # 不分页情况
    if not page_size:
        return groups, PageInfo(
            totalPage=1,
            totalCount=total_count,
            currentPage=1,
            pageSize=total_count
        )

    # 计算分页
    total_rounds = len(all_rounds)
    rounds_per_page = max(1, page_size // 10)  # 示例逻辑
    total_pages = (total_rounds + rounds_per_page - 1) // rounds_per_page

    # 获取当前页数据
    start_idx = (current_page - 1) * rounds_per_page
    end_idx = start_idx + rounds_per_page
    paginated_groups = {
        k: groups[k]
        for k in all_rounds[start_idx:end_idx]
    }

    return paginated_groups, PageInfo(
        totalPage=total_pages,
        totalCount=total_count,
        currentPage=current_page,
        pageSize=page_size
    )


# # 辅助函数（实际项目替换为数据库查询）
# def generate_mock_tasks():
#     return [...]  # 示例数据结构


def generate_mock_tasks() -> List[InspectionTask]:
    """生成符合接口要求的模拟任务数据"""
    # 1. 初始化基础数据
    task_statuses = ["completed", "failed"]
    task_types = ["ward_patrol", "corridor_inspection"]
    floors = ["8", "9", "10"]
    rooms = [f"{str(i).zfill(3)}" for i in range(300, 320)]  # 301, 302...319
    beds = [f"{str(i).zfill(2)}" for i in range(1, 6)]  # 01-05

    # 2. 生成时间范围（最近30天）
    end_time = datetime.now()
    start_time = end_time - timedelta(days=30)

    # 3. 生成任务数据（3个轮次，每轮次2-4个任务）
    tasks = []
    for round_id in ["1", "2", "3"]:  # 3个任务轮次
        num_tasks = random.randint(2, 4)  # 每轮次随机2-4个任务

        for idx in range(num_tasks):
            # 随机生成时间（确保开始时间早于结束时间）
            task_start = start_time + timedelta(
                seconds=random.randint(0, int((end_time - start_time).total_seconds())))
            task_end = task_start + timedelta(minutes=random.randint(5, 30))

            tasks.append(
                InspectionTask(
                    task_round=round_id,
                    task_id=str(len(tasks) + 1),  # 唯一ID
                    task_status=random.choice(task_statuses),
                    task_mode="0",
                    task_type=random.choice(task_types),
                    floor_number=random.choice(floors),
                    room_number=random.choice(rooms),
                    bed_number=random.choice(beds),
                    start_time=task_start,
                    end_time=task_end
                )
            )

    return tasks


def filter_by_time(tasks, start_time, end_time):
    # 时间范围过滤实现
    if start_time and end_time:
        tasks = [t for t in tasks if start_time <= t.start_time <= end_time]
    return tasks  # 时间过滤逻辑


async def get_task_results(
        page_size: Optional[int],
        page_number: int
) -> PaginatedResultResponse:
    # 1. 生成模拟数据（实际项目替换为数据库查询）
    mock_data = generate_mock_results(50)  # 生成50条模拟数据

    # 2. 分页处理
    if page_size is None:  # 无分页模式
        return PaginatedResultResponse(data=mock_data)

    # 计算分页参数
    total = len(mock_data)
    total_pages = (total + page_size - 1) // page_size

    # 页码有效性验证
    if page_number > total_pages and total > 0:
        page_number = total_pages  # 自动修正到最后一页

    # 计算数据切片范围
    start_index = (page_number - 1) * page_size
    end_index = start_index + page_size

    # 3. 构建响应
    return PaginatedResultResponse(
        status=0,
        msg="success",
        data=mock_data[start_index:end_index]
    )


def generate_mock_results(count: int) -> List[TaskResultItem]:
    """生成符合接口要求的模拟数据"""

    return [
        TaskResultItem(
            id=i + 1,
            inspection_task_status=random.choice(inspection_task_status_list),
            area_name=random.choice(areas),
            floor_number=str(random.randint(1, 10)),
            room_number=f"{random.randint(100, 130)}",
            bed_number=f"{random.randint(1, 8):02d}",
            patient_name=random.choice(names),
            body_position_exception_handle=random.choice(handle_states),
            liquid_level_exception_handle=random.choice(handle_states),
            catheter_dislocation_status=random.choice(handle_states),
            body_position_description="体位调整记录" if random.random() > 0.5 else "",
            liquid_level_description="液位补充记录" if random.random() > 0.5 else "",
            catheter_dislocation_description="导管固定处理" if random.random() > 0.5 else ""
        )
        for i in range(count)
    ]


async def update_task_result(request: TaskUpdateRequest) -> Dict:
    """处理任务更新逻辑（生产环境替换为数据库操作）"""
    # 1. 验证处理状态值 (0-3)
    valid_states = {0, 1, 2, 3}
    if (request.body_position_exception_handle not in valid_states or
        request.liquid_level_exception_handle not in valid_states or
        request.catheter_dislocation_exception_handle not in valid_states):
        return {
            "status": 400,
            "msg": "Invalid state value (must be 0-3)",
            "data": {"id": request.task_id}
        }

    # 2. 模拟更新操作（实际项目替换为DB更新）
    print(f"更新任务 {request.task_id}:")
    print(f"体位状态 -> {request.body_position_exception_handle}")
    print(f"液位状态 -> {request.liquid_level_exception_handle}")
    print(f"导管状态 -> {request.catheter_dislocation_exception_handle}")

    # 3. 返回成功响应
    return {
        "status": 0,
        "msg": "success",
        "data": {"id": request.task_id}
    }


async def update_task_status(request: DetectTaskUpdateRequest) -> dict:
    """处理任务状态更新（生产环境替换为数据库操作）"""
    # 1. 状态值验证（Pydantic已保证0-5范围）
    status_mapping = {
        0: "scheduled",
        1: "in_progress",
        2: "completed",
        3: "paused",
        4: "canceled",
        5: "failed"
    }

    # 2. 图片URL格式验证（可选）
    all_photos = (request.body_position_photos or []) + \
                 (request.liquid_level_photos or []) + \
                 (request.catheter_dislocation_photos or [])

    for url in all_photos:
        if not url.startswith(("http://", "https://")):
            raise HTTPException(
                status_code=400,
                detail=f"Invalid URL format: {url}"
            )

    # 3. 模拟数据库更新操作[7](@ref)
    print(f"更新任务 {request.task_id}:")
    print(f"新状态 -> {status_mapping[request.task_status]}")
    print(f"体位图片 -> {request.body_position_photos}")
    print(f"液位图片 -> {request.liquid_level_photos}")
    print(f"导管图片 -> {request.catheter_dislocation_photos}")

    # 4. 返回标准响应
    return DetectUpdateResponse(
        data={"id": request.task_id}
    ).dict()


async def get_task_flow_info(task_id: int, room_id: str) -> dict:
    """获取任务流程数据（模拟实现）"""
    # 1. 生成模拟数据
    mock_items = [
        generate_mock_item(task_id, room_id, i)
        for i in range(3)  # 模拟3条记录
    ]

    # 2. 构建响应
    return TaskFlowResponse(data=mock_items).dict()


def generate_mock_item(task_id: int, room_id: str, index: int) -> dict:
    """生成符合规范的模拟数据"""
    timestamp = datetime.now() - timedelta(hours=index)
    return TaskFlowItem(
        id=task_id,
        inspection_task_status=random.choice(inspection_task_status_list),
        area_name="病房区域",
        floor_number="8",
        room_number=room_id,
        bed_number=f"{index + 1:02d}",
        body_position_status=random.randint(0, 1),
        liquid_level_status=random.randint(0, 1),
        catheter_dislocation_status=random.randint(0, 1),
        body_position_updated_at=timestamp,
        liquid_level_updated_at=timestamp,
        catheter_dislocation_updated_at=timestamp,
        last_updated_at=timestamp
    ).dict()
