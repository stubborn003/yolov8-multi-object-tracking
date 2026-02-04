 智慧交通检测系统

本项目实现视频目标跟踪、预警、数据统计分析及可视化展示功能。利用 YOLO 模型检测目标，监测特定区域目标行为并预警，计算车速和统计车流量，通过图形化界面展示结果，并支持将统计信息存储到本地 MySQL 数据库中。

   功能特点

- ✅ 视频/摄像头实时车辆检测与跟踪
- ✅ 车辆速度计算与分析
- ✅ 车流量统计与可视化
- ✅ 图形化界面展示
- ✅ 语音警报功能
- ✅ 本地 MySQL 数据库存储

   文件描述

  核心文件

1.  main.py ：主程序，整合各模块功能，搭建图形化界面，初始化参数，处理视频帧，更新数据统计和界面显示。

2.  tracking_utils.py ：包含目标跟踪和预警核心函数，如计算交并比、初始化跟踪、非极大值抑制、处理视频帧。

3.  voice_utils.py ：实现语音警报功能，初始化语音引擎，定义播放语音警告函数。

4.  untitled_2.py ：Qt Designer 生成的 UI 文件，用于设计图形化界面布局和组件。

  模型和数据文件

5.  best.pt ：YOLO 模型权重文件，为目标检测和跟踪提供参数。

6.  car_test3.mp4 ：待处理的视频文件。

7.  result.mp4 ：处理后视频的保存路径。

8.  warning_frames ：存储警告帧图像的文件夹。

  数据库相关文件

9.  db_utils.py ：数据库工具类，负责连接 MySQL 数据库、创建表结构、插入和查询数据。

10.  db_integration.py ：数据库集成类，简化 main.py 中的数据库操作，提供存储统计信息的方法。

11.  test_db.py ：数据库测试脚本，用于验证数据库连接和数据存储功能。

  配置文件

12.  requirements.txt ：记录项目所需 Python 依赖库及其版本信息。

   数据库功能

  数据库结构

-  数据库名称 ：traffic_stats
-  表名称 ：traffic_statistics
-  字段 ：
  - id (自增主键)
  - timestamp (时间戳)
  - avg_speed (平均车速)
  - total_vehicles (累计车辆数)
  - current_vehicles (当前车辆数)
  - frame_count (处理帧数)
  - inference_speed (推理速度)
  - fps (帧率)

  如何启用数据库功能

1.  安装依赖 ：
   ```bash
   pip install pymysql cryptography
   ```

2.  在 main.py 中集成 ：
   - 在文件顶部导入：
     ```python
     from db_integration import DBIntegration
     ```
   - 在 MainApp 类的 __init__ 方法中初始化：
     ```python
     self.db_integration = DBIntegration()
     ```
   - 在 update_status_and_chart 方法中添加存储调用：
     ```python
     self.db_integration.store_statistics(
         self.speed_analyzer,
         self.current_vehicles,
         self.frame_count,
         self.inference_times,
         self.frame_times
     )
     ```
   - 在 closeEvent 方法中关闭连接：
     ```python
     if hasattr(self, 'db_integration'):
         self.db_integration.close()
     ```

  测试数据库功能

运行测试脚本验证数据库连接和数据存储功能：

```bash
python test_db.py
```

   环境要求

- Python 3.10+
- MySQL 数据库
- 依赖库：见 requirements.txt

   运行项目

1.  安装依赖 ：
   ```bash
   pip install -r requirements.txt
   ```

2.  运行主程序 ：
   ```bash
   python main.py
   ```

3.  选择视频源 ：
   - 点击"选择视频文件"按钮选择本地视频
   - 或点击"使用摄像头"按钮使用摄像头

4.  开始处理 ：
   - 点击"▶ 开始处理"按钮开始处理视频

   注意事项

- 数据库连接默认使用：
  - 主机：localhost
  - 用户名：root
  - 密码：123456
  - 数据库：traffic_stats

- 请确保 MySQL 服务正在运行
- 首次运行时会自动创建数据库和表结构
- 处理完成后会在数据库中存储统计信息

   本地环境

- Python 3.10 (trt env)
- CUDA 11.8+
- TensorRT 8.6.1 (可选，用于加速推理)