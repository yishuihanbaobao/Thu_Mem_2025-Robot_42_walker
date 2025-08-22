from datetime import datetime, timedelta
import random
from typing import List, Optional
from app.models.robot import RobotItem, PageInfo


async def get_robot_list(
        ps: Optional[int] = None,
        pn: int = 1,
) -> dict:
    # 生成模拟数据（实际项目中替换为数据库查询）
    mock_robots = generate_mock_robots()

    # 分页处理
    total_count = len(mock_robots)
    page_size = ps if ps is not None else total_count
    total_pages = (total_count + page_size - 1) // page_size if page_size > 0 else 1

    # 确保当前页码在有效范围内
    if pn < 1:
        pn = 1
    elif pn > total_pages and total_pages > 0:
        pn = total_pages

    # 计算数据切片
    start_index = (pn - 1) * page_size
    end_index = start_index + page_size
    paginated_list = mock_robots[start_index:end_index]

    # 构建分页信息
    page_info = PageInfo(
        totalPage=total_pages,
        totalCount=total_count,
        currentPage=pn,
        pageSize=page_size
    )

    # 构建响应
    return {
        "status": 0,
        "msg": "成功",
        "data": {
            "list": [item.dict() for item in paginated_list],
            "page": page_info.dict()
        }
    }


def generate_mock_robots() -> List[RobotItem]:
    """生成模拟机器人数据"""
    statuses = ['idle', 'navigating', 'inspecting', 'returning', 'charging', 'error', 'pause']
    models = ["T1000"]
    # models = ["T1000", "T800", "T600", "T400"]
    codes = [f"RB{str(i).zfill(5)}" for i in range(1, 101)]  # RB00001 到 RB00100

    robots = []
    # for i in range(100):  # 生成100个机器人
    for i in [0]:  # 限定为1个机器人
        status = random.choice(statuses)
        start_time = datetime.now() - timedelta(days=random.randint(0, 365))
        last_update_time = start_time + timedelta(hours=random.randint(1, 1000))

        # 10%的数据没有start_time
        has_start_time = random.random() > 0.1

        robots.append(
            RobotItem(
                robot_id=f"robot_{i + 1}",
                task_id=str(random.randint(1, 30)),
                code=codes[i],
                model=random.choice(models),
                status=status,
                start_time=start_time if has_start_time else None,
                last_update_time=last_update_time
            )
        )
    return robots
