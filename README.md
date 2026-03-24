# 智慧交通检测系统

基于YOLOv8的实时车辆检测与跟踪系统，具备车辆速度分析、流量统计、预警功能和数据库存储能力。

## 项目概述

本项目是一个功能完整的智慧交通检测系统，通过深度学习技术实现实时车辆检测、跟踪和分析。系统采用YOLOv8目标检测算法，结合PyQt5图形界面，提供直观的用户体验和丰富的数据可视化功能。

### 核心功能

- **实时车辆检测** - 基于YOLOv8的高精度车辆检测
- **多目标跟踪** - 基于ByteTrack的多目标跟踪与轨迹分析
- **速度计算** - 实时车辆速度分析与统计
- **流量统计** - 车流量实时统计与可视化
- **智能预警** - 非机动车闯入机动车道预警
- **数据存储** - MySQL数据库自动存储统计信息
- **图形界面** - 直观的PyQt5用户界面

## 项目结构

```
论文材料源码/
├── main.py                      # 主程序 - 系统核心逻辑
├── tracking_utils.py            # 目标跟踪工具类
├── db_utils.py                  # 数据库工具类
├── untitled_2.py                # Qt Designer生成的UI文件
├── requirements.txt             # Python依赖包列表
├── readme.txt                   # 项目说明文档
├── README.md                    # 项目详细说明文档
├── best.pt                      # YOLOv8模型权重文件
├── yolov8n_person_vehicle_fixed/ # YOLOv8训练结果目录
│   ├── args.yaml                # 训练参数配置
│   ├── results.csv              # 训练结果数据
│   ├── results.png              # 训练曲线图
│   ├── confusion_matrix.png     # 混淆矩阵
│   ├── PR_curve.png             # PR曲线
│   ├── F1_curve.png             # F1曲线
│   ├── labels.jpg               # 标签分布图
│   ├── train_batch*.jpg         # 训练样本图像
│   └── val_batch*_pred.jpg      # 验证集预测结果
└── warning_frames/              # 警告帧图像存储目录
```

## 快速开始

### 环境要求

- **Python**: 3.10+
- **CUDA**: 11.8+ (GPU加速，可选)
- **MySQL**: 5.7+ (数据库功能)

### 安装依赖

```bash
pip install -r requirements.txt
```

### 运行系统

```bash
python main.py
```

## 使用指南

### 1. 启动系统
运行`main.py`启动智慧交通检测系统，系统将显示图形用户界面。

### 2. 选择视频源
- **选择视频文件**: 点击"选择视频文件"按钮选择本地视频文件
- **使用摄像头**: 点击"使用摄像头"按钮使用摄像头实时检测

### 3. 开始检测
点击"▶ 开始处理"按钮开始车辆检测与跟踪。系统将实时显示：
- 视频画面与检测框
- 车辆统计信息
- 速度分析结果
- 流量变化图表

### 4. 查看结果
- **实时统计**: 界面右侧显示当前车辆数、平均速度、帧率等信息
- **流量图表**: 显示车辆流量变化趋势
- **预警信息**: 非机动车闯入时显示警告信息

## 技术架构

### 核心算法

#### 1. 目标检测 (YOLOv8)
- 使用训练好的YOLOv8n模型进行车辆检测
- 支持5种车辆类型：自行车、摩托车、汽车、公交车、卡车
- 实时检测速度可达30+FPS

#### 2. 目标跟踪 (ByteTrack)
- 基于YOLOv8内置的ByteTrack跟踪算法
- 车辆ID持续跟踪
- 轨迹分析和速度计算
- 卡尔曼滤波预测目标位置

#### 3. 速度分析
```
像素距离 → 实际距离 → 瞬时速度 → 滑动窗口平滑
```

### 数据库设计

#### 数据表结构
```sql
CREATE TABLE traffic_statistics (
    id INT AUTO_INCREMENT PRIMARY KEY,
    timestamp DATETIME NOT NULL,
    avg_speed FLOAT,           -- 平均车速
    total_vehicles INT,        -- 累计车辆数
    current_vehicles INT,      -- 当前车辆数
    frame_count INT,           -- 处理帧数
    inference_speed FLOAT,    -- 推理速度
    fps FLOAT,                 -- 系统帧率
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### 数据库配置
```python
host = 'localhost'
user = 'root'
password = '123456'
database = 'traffic_stats'
```

## 功能详解

### 车辆检测与分类
系统能够检测并分类以下车辆类型：
| 类别ID | 类别名称 | 说明 |
|--------|----------|------|
| 0 | bicycle | 自行车 |
| 1 | motorcycle | 摩托车 |
| 2 | car | 小汽车 |
| 3 | bus | 公交车 |
| 4 | truck | 卡车 |

### 预警机制
- **黄色区域**: 车辆计数区域，统计通过车辆
- **红色区域**: 预警区域，检测非机动车闯入
- **语音警报**: 检测到非机动车闯入时播放语音警告

### 模型训练结果
| 指标 | 数值 |
|------|------|
| mAP50 | 67.1% |
| mAP50-95 | 50.9% |
| Precision | 72.6% |
| Recall | 53.9% |

## 文件说明

### main.py - 主程序
```python
class MainApp(QtWidgets.QMainWindow):
    """主应用程序类，集成所有功能模块"""
    
class SpeedAnalyzer:
    """车辆速度分析器，计算车辆瞬时速度和平均速度"""
```

### tracking_utils.py - 跟踪工具
```python
initialize_tracking()     # 初始化跟踪参数
process_frame()          # 处理视频帧
calculate_iou()         # 计算交并比
```

### db_utils.py - 数据库工具
```python
class DatabaseUtils:
    """数据库工具类，管理MySQL连接和数据操作"""
```

## 自定义配置

### 修改检测参数
在`tracking_utils.py`中修改检测类别：
```python
OBJ_LIST = [1, 2, 3, 4, 5]      # 需要跟踪的目标类别
ALERT_OBJ_LIST = [1, 3]          # 需要发出警报的目标类别
```

### 调整数据库配置
在`db_utils.py`中修改数据库连接参数：
```python
def __init__(self, host='localhost', user='root', 
             password='123456', db='traffic_stats'):
```

### 自定义预警区域
在`tracking_utils.py`中修改多边形区域坐标：
```python
polygon_points = np.array([[0, 500], [0, 670], [1918, 630], [1918, 463]])
polygon_points1 = np.array([[120, 470], [1731, 428], [1918, 133], [1918, 0], [1350, 0]])
```

## 故障排除

### 常见问题

#### 1. 数据库连接失败
检查MySQL服务是否启动，确认用户名密码正确

#### 2. 模型加载失败
确保best.pt文件存在于项目目录中

#### 3. 视频文件无法读取
检查视频文件路径和格式是否支持

#### 4. 界面显示异常
检查PyQt5安装，确保依赖包版本兼容

### 性能优化建议

1. **GPU加速**: 确保CUDA和cuDNN正确安装
2. **模型优化**: 可根据需要选择YOLOv8不同尺寸模型
3. **分辨率调整**: 降低输入视频分辨率可提高处理速度
4. **数据库优化**: 定期清理历史数据，保持数据库性能

## 许可证

本项目采用MIT许可证。

## 联系方式

- 项目地址: https://github.com/stubborn003/yolov8-multi-object-tracking

---

**智慧交通检测系统** - 让交通管理更智能、更高效！
