import sys
sys.path.append(sys.argv[1])  # 确保路径为项目根目录 /Users/macbookpro/Desktop/Projects/Robot_THU/ /root/fanwenke/Robot_42_walker/
from fastapi import FastAPI
from app.routers.v1 import inspection, robot, inspectiontaskdelresult
from app.routers.v1 import hospitalregistration
from app.routers.v1 import vitalsigns

app = FastAPI(title="巡检管理系统", version="1.0.0")

# 注册路由
app.include_router(inspection.router)
app.include_router(robot.router)
app.include_router(inspectiontaskdelresult.router)
app.include_router(hospitalregistration.router)
app.include_router(vitalsigns.router)

# 高并发配置示例
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8089,
        workers=1,  # 假设 2 核 CPU：2×2+1=5
        timeout_keep_alive=30,
        limit_concurrency=1000  # 防过载
        # log_level="warning"      # 生产日志级别
    )

