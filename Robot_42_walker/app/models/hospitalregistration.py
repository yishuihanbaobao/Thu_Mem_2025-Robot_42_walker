"""
    巡检数据模型
"""
from pydantic import BaseModel
from pydantic import RootModel
from datetime import datetime
from typing import List, Optional
from pydantic import Field, conint


# CREATE TABLE hospital_registration (
#     id INT AUTO_INCREMENT PRIMARY KEY COMMENT '主键ID',
#     hospital_registration_type ENUM('入院评估', '格拉斯哥昏迷评估', '身体约束评估') COMMENT '入院/出院',
#     department VARCHAR(255) COMMENT '科室',
#     bed_number INT COMMENT '床号',
#     patient_name VARCHAR(255) COMMENT '姓名',
#     age INT COMMENT '年龄',
#     gender ENUM('男', '女') COMMENT '性别',
#     hospital_number VARCHAR(255) COMMENT '住院号',
#     admission_date DATETIME COMMENT '入院日期',
#     admission_diagnosis TEXT COMMENT '入院诊断',
#     admission_method SET('门诊', '急诊', '步行', '轮椅', '平车') COMMENT '入院方式',
#     contact_person VARCHAR(255) COMMENT '联系人',
#     contact_phone VARCHAR(20) COMMENT '联系电话',
#     body_temperature DECIMAL(5,2) COMMENT '体温 (°C)',
#     heart_rate INT COMMENT '心率 (次/分)',
#     respiratory_rate INT COMMENT '呼吸 (次/分)',
#     blood_pressure_systolic INT COMMENT '收缩压 (mmHg)',
#     blood_pressure_diastolic INT COMMENT '舒张压 (mmHg)',
#     weight DECIMAL(5,2) COMMENT '体重 (kg)',
#     language_proficiency ENUM('清晰', '含糊', '失语', '方言', '其他') COMMENT '语言表达',
#     language_other TEXT COMMENT '语言表达_其他',
#     consciousness ENUM('清醒', '模糊', '嗜睡', '躁动', '昏迷', '其他') COMMENT '意识',
#     consciousness_other TEXT COMMENT '意识_其他',
#     respiration_condition TEXT COMMENT '呼吸情况',
#     respiration_other TEXT COMMENT '呼吸情况_其他',
#     skin_condition TEXT COMMENT '皮肤情况',
#     skin_other TEXT COMMENT '皮肤情况_其他',
#     pressure_injury_site1 VARCHAR(255) COMMENT '压伤部位1',
#     pressure_injury_area1 DECIMAL(10,2) COMMENT '压伤面积1 (cm²)',
#     pressure_injury_site2 VARCHAR(255) COMMENT '压伤部位2',
#     pressure_injury_area2 DECIMAL(10,2) COMMENT '压伤面积2 (cm²)',
#     pressure_injury_site3 VARCHAR(255) COMMENT '压伤部位3',
#     pressure_injury_area3 DECIMAL(10,2) COMMENT '压伤面积3 (cm²)',
#     injury_site VARCHAR(255) COMMENT '破损/外伤部位',
#     injury_area DECIMAL(10,2) COMMENT '破损/外伤面积 (cm²)',
#     self_care_ability ENUM('自理', '部分依赖', '完全依赖') COMMENT '活动自理',
#     barthel_index INT COMMENT 'Barthel指数评分',
#     sleep_condition TEXT COMMENT '睡眠情况',
#     sleep_other TEXT COMMENT '睡眠情况_其他',
#     smoking ENUM('吸', '不吸', '戒烟') COMMENT '吸烟',
#     drinking ENUM('饮酒', '不饮', '偶饮', '已戒酒') COMMENT '饮酒',
#     urination TEXT COMMENT '小便',
#     urination_other TEXT COMMENT '小便_其他',
#     defecation TEXT COMMENT '大便',
#     defecation_other TEXT COMMENT '大便_其他',
#     vomiting ENUM('有', '无') COMMENT '呕吐',
#     vein_condition TEXT COMMENT '静脉管路',
#     vein_type1 ENUM('是', '否') COMMENT '静脉管路1_类型',
#     vein_fixed1 ENUM('是', '否') COMMENT '静脉管路1_固定在位',
#     vein_unobstructed1 ENUM('是', '否') COMMENT '静脉管路1_通畅',
#     vein_other1 TEXT COMMENT '静脉管路1_其他',
#     vein_type2 ENUM('是', '否') COMMENT '静脉管路2_类型',
#     vein_fixed2 ENUM('是', '否') COMMENT '静脉管路2_固定在位',
#     vein_unobstructed2 ENUM('是', '否') COMMENT '静脉管路2_通畅',
#     vein_other2 TEXT COMMENT '静脉管路2_其他',
#     drainage_tube_type1 VARCHAR(255) COMMENT '引流管1_类型',
#     drainage_tube_fixed1 ENUM('是', '否') COMMENT '引流管1_固定在位',
#     drainage_tube_unobstructed1 ENUM('是', '否') COMMENT '引流管1_通畅',
#     drainage_tube_property1 TEXT COMMENT '引流管1_引流液性质',
#     drainage_tube_volume1 DECIMAL(10,2) COMMENT '引流管1_量 (ml)',
#     drainage_tube_type2 VARCHAR(255) COMMENT '引流管2_类型',
#     drainage_tube_fixed2 ENUM('是', '否') COMMENT '引流管2_固定在位',
#     drainage_tube_unobstructed2 ENUM('是', '否') COMMENT '引流管2_通畅',
#     drainage_tube_property2 TEXT COMMENT '引流管2_引流液性质',
#     drainage_tube_volume2 DECIMAL(10,2) COMMENT '引流管2_量 (ml)',
#     allergy_history TEXT COMMENT '过敏史',
#     allergy_drug TEXT COMMENT '过敏药物',
#     allergy_food TEXT COMMENT '过敏食物',
#     other_allergy TEXT COMMENT '其他过敏',
#     weight_change_3m DECIMAL(10,2) COMMENT '近3个月体重下降值 (kg)',
#     weight_loss_3m ENUM('是', '否') COMMENT '近3个月长期卧床',
#     weight_change_6m DECIMAL(10,2) COMMENT '近6个月体重下降值 (kg)',
#     weight_loss_6m ENUM('是', '否') COMMENT '近6个月长期卧床',
#     diet_intake_1w ENUM('0-20%', '20-50%', '50-70%', '>70%') COMMENT '近1周经口进食摄入减少',
#     doctor_notification ENUM('是', '否') COMMENT '告知医生',
#     admission_education TEXT COMMENT '入院宣教',
#     first_nursing_record TEXT COMMENT '入院首次护理记录',
#     nursing_level ENUM('特级护理', '一级护理', '二级护理', '三级护理') COMMENT '护理级别',
#     information_source ENUM('病人', '亲属', '朋友', '其他') COMMENT '资料来源',
#     information_source_other TEXT COMMENT '资料来源_其他',
#     nurse_signature VARCHAR(255) COMMENT '护士签名',
#     nurse_signature_time DATETIME COMMENT '护士签名时间',
#     assessment_time DATETIME COMMENT '评估时间',
#     health_guidance TEXT COMMENT '健康指导',
#     instruction_content TEXT COMMENT '指导内容',
#     medication_guidance TEXT COMMENT '用药指导',
#     diet_guidance TEXT COMMENT '饮食指导',
#     barthel_index_score INT COMMENT 'Barthel指数评分（重复字段，可考虑合并或删除）', -- 假设这是重复字段，根据实际情况调整
#     remarks TEXT COMMENT '备注',
#     record_time DATETIME COMMENT '记录时间'
# ) COMMENT='医院信息登记表';

# -- 添加索引
# CREATE INDEX idx_patient_name ON hospital_registration(patient_name);
# CREATE INDEX idx_hospital_number ON hospital_registration(hospital_number);
# CREATE INDEX idx_admission_date ON hospital_registration(admission_date);
# CREATE INDEX idx_record_time ON hospital_registration(record_time);


class HostpitalRegistration(BaseModel):
    id: Optional[int] = 0
    hospital_registration_type: Optional[str] = ''
    department: Optional[str] = ''
    bed_number: Optional[int] = 0
    patient_name: str
    age: Optional[int] = 0
    gender: Optional[str] = ''
    hospital_number: str
    admission_date: Optional[datetime] = None
    admission_diagnosis: Optional[str] = ''
    admission_method: Optional[set] = None
    contact_person: Optional[str] = ''
    contact_phone: Optional[str] = ''
    body_temperature: Optional[float] = ''
    heart_rate: Optional[int] = 0
    respiratory_rate: Optional[int] = 0
    blood_pressure_systolic: Optional[int] = 0
    blood_pressure_diastolic:Optional[int] = 0
    weight: Optional[float] = 0.0
    language_proficiency: Optional[str] = ''
    language_other: Optional[str] = ''
    consciousness: Optional[str] = ''
    consciousness_other: Optional[str] = ''
    respiration_condition: Optional[str] = ''
    respiration_other: Optional[str] = ''
    skin_condition: Optional[str] = ''
    skin_other: Optional[str] = ''
    pressure_injury_site1: Optional[str] = ''
    pressure_injury_area1: Optional[float] = 0.0
    pressure_injury_site2: Optional[str] = ''
    pressure_injury_area2: Optional[float] = 0.0
    pressure_injury_site3: Optional[str] = ''
    pressure_injury_area3: Optional[float] = 0.0
    injury_site: Optional[str] = '' 
    injury_area: Optional[float] = 0.0
    self_care_ability: Optional[str] = ''
    barthel_index: Optional[int] = 0
    sleep_condition: Optional[str] = ''
    sleep_other: Optional[str] = ''
    smoking: Optional[str] = ''
    drinking: Optional[str] = ''
    urination: Optional[str] = ''
    urination_other: Optional[str] = ''
    defecation: Optional[str] = ''
    defecation_other:Optional[str] = ''
    vomiting: Optional[str] = ''
    vein_condition: Optional[str] = ''
    vein_type1: Optional[str] = ''
    vein_fixed1: Optional[str] = ''
    vein_unobstructed1: Optional[str] = ''
    vein_other1: Optional[str] = ''
    vein_type2: Optional[str] = ''
    vein_fixed2: Optional[str] = ''
    vein_unobstructed2: Optional[str] = ''
    vein_other2: Optional[str] = ''
    drainage_tube_type1: Optional[str] = ''
    drainage_tube_fixed1: Optional[str] = ''
    drainage_tube_unobstructed1: Optional[str] = ''
    drainage_tube_property1: Optional[str] = ''
    drainage_tube_volume1: Optional[float] = 0.0
    drainage_tube_type2: Optional[str] = ''
    drainage_tube_fixed2: Optional[str] = ''
    drainage_tube_unobstructed2: Optional[str] = ''
    drainage_tube_property2: Optional[str] = ''
    drainage_tube_volume2: Optional[float] = 0.0
    allergy_history: Optional[str] = ''
    allergy_drug: Optional[str] = ''
    allergy_food: Optional[str] = ''
    other_allergy: Optional[str] = ''
    weight_change_3m: Optional[float] = 0.0
    weight_loss: Optional[str] = ''
    weight_change_6m: Optional[float] = 0.0
    weight_loss_6m: Optional[str] = ''
    diet_intake_1w: Optional[str] = ''
    doctor_notification: Optional[str] = ''
    admission_education: Optional[str] = ''
    first_nursing_record: Optional[str] = ''
    nursing_level: Optional[str] = ''
    information_source: Optional[str] = ''
    information_source_other: Optional[str] = ''
    nurse_signature: Optional[str] = ''
    nurse_signature_time: Optional[datetime] = None
    assessment_time: Optional[datetime] = None
    health_guidance: Optional[str] = ''
    instruction_content: Optional[str] = ''
    medication_guidance: Optional[str] = ''
    diet_guidance: Optional[str] = ''
    barthel_index_score: Optional[int] = 0
    remarks: Optional[str] = ''
    record_time: Optional[datetime] = None

class HostpitalRegistrationGroup(RootModel):  # 继承 RootModel
    root: List[HostpitalRegistration]       

class PageInfo(BaseModel):
    totalPage: int
    totalCount: int
    currentPage: int
    pageSize: int

class HostpitalRegistrationResponseData(BaseModel):
    list: HostpitalRegistrationGroup
    page: PageInfo

class PaginatedHostpitalRegistrationResponse(BaseModel):
    status: int = 0
    msg: str = "成功"
    data: HostpitalRegistrationResponseData


class HostpitalRegistrationUpdateRequest(BaseModel):
    """更新请求体模型"""
    id: Optional[int] = 0
    hospital_registration_type: Optional[str] = ''
    department: Optional[str] = ''
    bed_number: Optional[int] = 0
    patient_name: Optional[str] = ''
    age: Optional[int] = 0
    gender: Optional[str] = ''
    hospital_number: Optional[str] = ''
    admission_date: Optional[datetime] = None
    admission_diagnosis: Optional[str] = ''
    admission_method: Optional[set] = None
    contact_person: Optional[str] = ''
    contact_phone: Optional[str] = ''
    body_temperature: Optional[float] = 0.0
    heart_rate: Optional[int] = 0
    respiratory_rate: Optional[int] = 0
    blood_pressure_systolic: Optional[int] = 0
    blood_pressure_diastolic: Optional[int] = 0
    weight: Optional[float] = 0.0
    language_proficiency: Optional[str] = ''
    language_other: Optional[str] = ''
    consciousness: Optional[str] = ''
    consciousness_other: Optional[str] = ''
    respiration_condition: Optional[str] = ''
    respiration_other: Optional[str] = ''
    skin_condition: Optional[str] = ''
    skin_other: Optional[str] = ''
    pressure_injury_site1: Optional[str] = ''
    pressure_injury_area1: Optional[float] = 0.0
    pressure_injury_site2: Optional[str] = ''
    pressure_injury_area2: Optional[float] = 0.0
    pressure_injury_site3: Optional[str] = ''
    pressure_injury_area3: Optional[float] = 0.0
    injury_site: Optional[str] = ''
    injury_area: Optional[float] = 0.0
    self_care_ability: Optional[str] = ''
    barthel_index: Optional[int] = 0
    sleep_condition: Optional[str] = ''
    sleep_other: Optional[str] = ''
    smoking: Optional[str] = ''
    drinking: Optional[str] = ''
    urination: Optional[str] = ''
    urination_other: Optional[str] = ''
    defecation: Optional[str] = ''
    defecation_other: Optional[str] = ''
    vomiting: Optional[str] = ''
    vein_condition: Optional[str] = ''
    vein_type1: Optional[str] = ''
    vein_fixed1: Optional[str] = ''
    vein_unobstructed1: Optional[str] = ''
    vein_other1: Optional[str] = ''
    vein_type2: Optional[str] = ''
    vein_fixed2: Optional[str] = ''
    vein_unobstructed2: Optional[str] = ''
    vein_other2: Optional[str] = ''
    drainage_tube_type1: Optional[str] = ''
    drainage_tube_fixed1: Optional[str] = ''
    drainage_tube_unobstructed1: Optional[str] = ''
    drainage_tube_property1: Optional[str] = ''
    drainage_tube_volume1: Optional[float] = 0.0
    drainage_tube_type2: Optional[str] = ''
    drainage_tube_fixed2: Optional[str] = ''
    drainage_tube_unobstructed2: Optional[str] = ''
    drainage_tube_property2: Optional[str] = ''
    drainage_tube_volume2: Optional[float] = 0.0
    allergy_history: Optional[str] = ''
    allergy_drug: Optional[str] = ''
    allergy_food: Optional[str] = ''
    other_allergy: Optional[str] = ''
    weight_change_3m: Optional[float] = 0.0
    weight_loss: Optional[str] = ''
    weight_change_6m: Optional[float] = 0.0
    weight_loss_6m: Optional[str] = ''
    diet_intake_1w: Optional[str] = ''
    doctor_notification: Optional[str] = ''
    admission_education: Optional[str] = ''
    first_nursing_record: Optional[str] = ''
    nursing_level: Optional[str] = ''
    information_source: Optional[str] = ''
    information_source_other: Optional[str] = ''
    nurse_signature: Optional[str] = ''
    nurse_signature_time: Optional[datetime] = None
    assessment_time: Optional[datetime] = None
    health_guidance: Optional[str] = ''
    instruction_content: Optional[str] = ''
    medication_guidance: Optional[str] = ''
    diet_guidance: Optional[str] = ''
    doctor_notification: Optional[str] = ''
    admission_education: Optional[str] = ''
    first_nursing_record: Optional[str] = ''
    nursing_level: Optional[str] = ''
    information_source: Optional[str] = ''
    information_source_other: Optional[str] = ''
    nurse_signature: Optional[str] = ''
    nurse_signature_time: Optional[datetime] = None
    assessment_time: Optional[datetime] = None
    health_guidance: Optional[str] = ''
    instruction_content: Optional[str] = ''
    medication_guidance: Optional[str] = ''
    diet_guidance: Optional[str] = ''
    barthel_index_score: Optional[int] = 0
    remarks: Optional[str] = ''
    record_time: Optional[datetime] = None

class UpdateResponseData(BaseModel):
    """响应数据模型"""
    id: int

class UpdateResponse(BaseModel):
    """标准响应结构"""
    status: int = 0
    msg: str = "success"
    data: UpdateResponseData

class HostpitalRegistrationFlowResponse(BaseModel):
    status: int = 0
    msg: str = "success"
    data: List[HostpitalRegistration]  # 直接返回列表结构
