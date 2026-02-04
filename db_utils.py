#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
数据库工具类 - 智慧交通检测系统

功能：
- MySQL数据库连接管理
- 自动创建数据库和表结构
- 交通统计信息存储
- 错误处理和连接管理

数据库配置：
- 主机：localhost
- 用户名：root  
- 密码：123456
- 数据库：traffic_stats

作者：智慧交通检测系统开发团队
版本：v1.0
日期：2024年
"""

import pymysql
import time
import datetime

class DatabaseUtils:
    def __init__(self, host='localhost', user='root', password='123456', db='traffic_stats'):
        """
        初始化数据库连接
        :param host: 数据库主机地址
        :param user: 数据库用户名
        :param password: 数据库密码
        :param db: 数据库名称
        """
        self.host = host
        self.user = user
        self.password = password
        self.db = db
        self.connection = None
        self.cursor = None
        self.connect()
        self.create_table()
    
    def connect(self):
        """连接到MySQL数据库"""
        try:
            self.connection = pymysql.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                charset='utf8mb4',
                cursorclass=pymysql.cursors.DictCursor
            )
            self.cursor = self.connection.cursor()
            
            # 创建数据库（如果不存在）
            self.cursor.execute(f"CREATE DATABASE IF NOT EXISTS {self.db}")
            self.cursor.execute(f"USE {self.db}")
            print("数据库连接成功")
        except Exception as e:
            print(f"数据库连接失败: {e}")
    
    def create_table(self):
        """创建流量统计表"""
        try:
            # 创建流量统计表
            create_table_sql = """
            CREATE TABLE IF NOT EXISTS traffic_statistics (
                id INT AUTO_INCREMENT PRIMARY KEY,
                timestamp DATETIME NOT NULL,
                avg_speed FLOAT,
                total_vehicles INT,
                current_vehicles INT,
                frame_count INT,
                inference_speed FLOAT,
                fps FLOAT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
            self.cursor.execute(create_table_sql)
            self.connection.commit()
            print("数据表创建成功")
        except Exception as e:
            print(f"创建数据表失败: {e}")
    
    def insert_statistics(self, avg_speed, total_vehicles, current_vehicles, frame_count, inference_speed, fps):
        """插入统计信息"""
        try:
            insert_sql = """
            INSERT INTO traffic_statistics 
            (timestamp, avg_speed, total_vehicles, current_vehicles, frame_count, inference_speed, fps)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            """
            timestamp = datetime.datetime.now()
            self.cursor.execute(insert_sql, (timestamp, avg_speed, total_vehicles, current_vehicles, 
                                           frame_count, inference_speed, fps))
            self.connection.commit()
            return True
        except Exception as e:
            print(f"插入数据失败: {e}")
            return False
    
    def close(self):
        """关闭数据库连接"""
        if self.cursor:
            self.cursor.close()
        if self.connection:
            self.connection.close()
        print("数据库连接已关闭")