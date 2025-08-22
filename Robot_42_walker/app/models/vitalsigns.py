"""
    生命体征数据模型
"""
from pydantic import BaseModel
from pydantic import RootModel
from datetime import datetime
from typing import List, Optional
from pydantic import Field, conint

#mysql 建表语句
"""
CREATE TABLE vital_signs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    body_temperature DECIMAL(5,2) COMMENT '体温 (°C)',
    heart_rate INT COMMENT '心率 (次/分)',
    systolic_pressure INT COMMENT '收缩压 (mmHg)',
    diastolic_pressure INT COMMENT '舒张压 (mmHg)',
    blood_sugar DECIMAL(5,2) COMMENT '血糖 (mmol/L，浮点)',
    intake_time DATETIME COMMENT '入量发生时间',
    intake_name VARCHAR(255) COMMENT '入量名称',
    intake_value DECIMAL(5,2) COMMENT '入量量值 (ml/g)',
    output_time DATETIME COMMENT '出量发生时间',
    output_name VARCHAR(255) COMMENT '出量名称',
    output_value DECIMAL(5,2) COMMENT '出量量值 (ml/g)',
    nurse_signature VARCHAR(255) COMMENT '护士签名',
    record_time DATETIME COMMENT '记录时间'
) COMMENT='生命体征信息表';

-- 添加索引
CREATE INDEX idx_body_temperature ON patient_admission(body_temperature);
CREATE INDEX idx_heart_rate ON patient_admission(heart_rate);
CREATE INDEX idx_blood_pressure ON patient_admission(systolic_pressure, diastolic_pressure);
CREATE INDEX idx_record_time ON patient_admission(record_time);
*/
"""

class VitalSigns(BaseModel):
    id: Optional[int] = None
    body_temperature: Optional[float] = 0.0
    heart_rate: Optional[int] = 0.0
    systolic_pressure: Optional[int] = 0
    diastolic_pressure: Optional[int] = 0
    blood_sugar: Optional[float] = 0.0
    intake_time: Optional[datetime] = None
    intake_name: Optional[str] = ''
    intake_value: Optional[float] = 0.0
    output_time: Optional[datetime] = None
    output_name: Optional[str] = ''
    output_value: Optional[float] = 0.0
    nurse_signature: Optional[str] =''
    record_time: Optional[datetime] = None

class VitalSignsGroup(RootModel):  # 继承 RootModel
    root: List[VitalSigns]       # 字段名改为 root（小写）


class PageInfo(BaseModel):
    totalPage: int
    totalCount: int
    currentPage: int
    pageSize: int


class PaginatedVitalsignsResponseData(BaseModel):
    list: VitalSignsGroup
    page: PageInfo


class PaginatedVitalsignsResponse(BaseModel):
    status: int = 0
    msg: str = "成功"
    data: PaginatedVitalsignsResponseData


class VitalsignsUpdateRequest(BaseModel):
    """更新请求体模型"""
    id: Optional[int] = None
    body_temperature: Optional[float] = 0.0
    heart_rate: Optional[int] = 0.0
    systolic_pressure: Optional[int] = 0
    diastolic_pressure: Optional[int] = 0
    blood_sugar: Optional[float] = 0.0
    intake_time: Optional[datetime] = None
    intake_name: Optional[str] = ''
    intake_value: Optional[float] = 0.0
    output_time: Optional[datetime] = None
    output_name: Optional[str] = ''
    output_value: Optional[float] = 0.0
    nurse_signature: Optional[str] =''
    record_time: Optional[datetime] = None

class UpdateResponseData(BaseModel):
    """响应数据模型"""
    id: int


class UpdateResponse(BaseModel):
    """标准响应结构"""
    status: int = 0
    msg: str = "success"
    data: UpdateResponseData

class VitalSignsFlowResponse(BaseModel):
    status: int = 0
    msg: str = "success"
    data: List[VitalSigns]  # 直接返回列表结构
