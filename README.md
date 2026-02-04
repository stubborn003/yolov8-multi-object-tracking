# 智慧交通检测系统

基于YOLOv8的实时车辆检测与跟踪系统，具备车辆速度分析、流量统计、预警功能和数据库存储能力。

## 📋 项目概述

本项目是一个功能完整的智慧交通检测系统，通过深度学习技术实现实时车辆检测、跟踪和分析。系统采用YOLOv8目标检测算法，结合PyQt5图形界面，提供直观的用户体验和丰富的数据可视化功能。

### ✨ 核心功能

- **🚗 实时车辆检测** - 基于YOLOv8的高精度车辆检测
- **📊 车辆跟踪** - 多目标跟踪与轨迹分析
- **⚡ 速度计算** - 实时车辆速度分析与统计
- **📈 流量统计** - 车流量实时统计与可视化
- **🔊 语音预警** - 非机动车闯入机动车道预警
- **💾 数据存储** - MySQL数据库自动存储统计信息
- **🎯 图形界面** - 直观的PyQt5用户界面

## 📁 项目结构

```
论文材料源码/
├── main.py                 # 主程序 - 系统核心逻辑
├── tracking_utils.py       # 目标跟踪工具类
├── db_utils.py            # 数据库工具类
├── untitled_2.py          # Qt Designer生成的UI文件
├── requirements.txt       # Python依赖包列表
├── readme.txt            # 原始项目说明文档
├── README.md             # 项目详细说明文档
├── best.pt               # YOLOv8模型权重文件
├── car_test3.mp4         # 测试视频文件
├── yolov8s_vehicle_best/ # YOLOv8训练结果目录
│   ├── weights/
│   │   ├── best.pt       # 最佳模型权重
│   │   ├── last.pt       # 最后训练权重
│   │   └── epoch*.pt     # 各阶段训练权重
│   ├── results.csv       # 训练结果数据
│   ├── *.png             # 训练曲线图
│   └── *.jpg             # 训练样本图像
├── __pycache__/          # Python编译缓存文件
└── .idea/                # PyCharm项目配置目录
```

## 🚀 快速开始

### 环境要求

- **Python**: 3.10+
- **CUDA**: 11.8+ (GPU加速，可选)
- **MySQL**: 5.7+ (数据库功能)

### 安装依赖

```bash
# 安装Python依赖
pip install -r requirements.txt

# 或者手动安装核心依赖
pip install torch ultralytics opencv-python numpy
pip install PyQt5 matplotlib pymysql pyttsx3
```

### 运行系统

```bash
# 启动主程序
cd "论文材料源码"
python main.py
```

## 🎮 使用指南

### 1. 启动系统
运行`main.py`启动智慧交通检测系统，系统将显示图形用户界面。

### 2. 选择视频源
- **选择视频文件**: 点击"选择视频文件"按钮选择本地视频文件
- **使用摄像头**: 点击"切换摄像头"按钮使用摄像头实时检测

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

## 🔧 技术架构

### 核心算法

#### 1. 目标检测 (YOLOv8)
- 使用预训练的YOLOv8模型进行车辆检测
- 支持5种车辆类型：汽车、卡车、公交车、摩托车、自行车
- 实时检测速度可达30+FPS

#### 2. 目标跟踪
- 基于检测框的跟踪算法
- 车辆ID持续跟踪
- 轨迹分析和速度计算

#### 3. 速度分析
```python
# 速度计算原理
像素距离 → 实际距离 → 瞬时速度 → 平滑速度
```

### 数据库设计

#### 数据表结构
```sql
CREATE TABLE traffic_statistics (
    id INT AUTO_INCREMENT PRIMARY KEY,
    timestamp DATETIME NOT NULL,
    avg_speed FLOAT,           -- 平均车速 (km/h)
    total_vehicles INT,        -- 累计车辆数
    current_vehicles INT,      -- 当前车辆数
    frame_count INT,           -- 处理帧数
    inference_speed FLOAT,    -- 推理速度 (ms)
    fps FLOAT,                 -- 系统帧率
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### 数据库配置
```python
# 默认配置 (可在db_utils.py中修改)
host = 'localhost'
user = 'root'
password = '123456'
database = 'traffic_stats'
```

## 📊 功能详解

### 车辆检测与分类
系统能够检测并分类以下车辆类型：
- **0: car** - 轿车
- **1: truck** - 卡车
- **2: bus** - 公交车
- **3: motorcycle** - 摩托车
- **4: bicycle** - 自行车

### 预警机制
- **黄色区域**: 车辆计数区域，统计通过车辆
- **红色区域**: 预警区域，检测非机动车闯入
- **语音警报**: 检测到非机动车时播放语音警告

### 性能指标
- **检测精度**: mAP50 > 0.68
- **处理速度**: 30+ FPS (GPU加速)
- **跟踪稳定性**: 车辆ID持续跟踪

## 🔍 文件说明

### main.py - 主程序
```python
# 主要类说明
class MainApp(QtWidgets.QMainWindow):
    """主应用程序类，集成所有功能模块"""
    
class SpeedAnalyzer:
    """车辆速度分析器，计算车辆瞬时速度和平均速度"""
```

### tracking_utils.py - 跟踪工具
```python
# 主要函数
initialize_tracking()     # 初始化跟踪参数
process_frame()          # 处理视频帧
calculate_iou()         # 计算交并比
```

### db_utils.py - 数据库工具
```python
class DatabaseUtils:
    """数据库工具类，管理MySQL连接和数据操作"""
    
    def connect()        # 连接数据库
    def create_table()   # 创建数据表
    def insert_statistics() # 插入统计信息
```

### untitled_2.py - 用户界面
```python
class Ui_MainWindow:
    """主窗口界面类，由Qt Designer生成"""
    
    def setupUi()        # 设置界面布局
```

## 🛠️ 自定义配置

### 修改检测参数
在`main.py`中修改YOLOv8检测参数：
```python
# 修改检测置信度阈值
results = model.track(frame, conf=0.5, iou=0.45)
```

### 调整数据库配置
在`db_utils.py`中修改数据库连接参数：
```python
def __init__(self, host='your_host', user='your_user', 
             password='your_password', db='your_database'):
```

### 自定义预警区域
在`tracking_utils.py`中修改多边形区域坐标：
```python
# 黄色区域 (车辆计数)
polygon_points = np.array([[0, 500], [0, 670], [1918, 630], [1918, 463]])

# 红色区域 (预警区域)  
polygon_points1 = np.array([[120, 470], [1731, 428], [1918, 133], [1918, 0], [1350, 0]])
```

## 🐛 故障排除

### 常见问题

#### 1. 数据库连接失败
```
错误: 数据库连接失败
解决方案: 检查MySQL服务是否启动，确认用户名密码正确
```

#### 2. 模型加载失败
```
错误: 模型文件不存在
解决方案: 确保best.pt文件存在于项目目录中
```

#### 3. 视频文件无法读取
```
错误: 无法读取视频文件
解决方案: 检查视频文件路径和格式是否支持
```

#### 4. 界面显示异常
```
错误: 界面组件显示异常
解决方案: 检查PyQt5安装，确保依赖包版本兼容
```

### 性能优化建议

1. **GPU加速**: 确保CUDA和cuDNN正确安装
2. **模型优化**: 可根据需要选择YOLOv8不同尺寸模型
3. **分辨率调整**: 降低输入视频分辨率可提高处理速度
4. **数据库优化**: 定期清理历史数据，保持数据库性能

## 📈 扩展功能

### 计划中的功能
- [ ] 多摄像头支持
- [ ] 历史数据查询与分析
- [ ] 报表生成与导出
- [ ] 移动端应用
- [ ] 云端数据同步

### 二次开发接口
系统提供清晰的模块化接口，便于功能扩展：
- `SpeedAnalyzer`类: 速度分析算法扩展
- `DatabaseUtils`类: 数据库操作扩展
- `tracking_utils`模块: 跟踪算法改进

## 🤝 贡献指南

欢迎提交Issue和Pull Request来改进项目！

### 开发规范
- 遵循PEP 8代码规范
- 添加适当的注释和文档
- 确保向后兼容性
- 提交前进行充分测试

## 📄 许可证

本项目采用MIT许可证，详见LICENSE文件。

## 📞 联系我们

如有问题或建议，请联系开发团队：
- 邮箱: dev-team@example.com
- 项目地址: https://github.com/your-repo/traffic-detection-system

---

**智慧交通检测系统** - 让交通管理更智能、更高效！