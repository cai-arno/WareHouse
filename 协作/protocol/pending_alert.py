#!/usr/bin/env python3
"""
待发飞书通知队列
Monitor 检测到新任务时写入，openclaw 每次回复用户前检查此文件
"""
from pathlib import Path

TASK_QUEUE_FILE = Path("/home/arno/Object/项目/伴学网/协作/tasks/.pending_task_alert")
