#!/usr/bin/env python3
"""
天衡任务调度器
每3分钟检查 .pending_task，有任务则通过 ACP 调用天衡处理
"""
import os, sys, json, datetime

TASKS_DIR = "/home/arno/Object/bxw/协作/tasks"
PENDING_FILE = os.path.join(TASKS_DIR, ".pending_task")
TASK_FILE = os.path.join(TASKS_DIR, "task_to_tianheng.json")
RESULT_FILE = os.path.join(TASKS_DIR, "task_to_shuji.json")
HEARTBEAT_LOG = os.path.join(TASKS_DIR, "heartbeat.log")

TS = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def log(msg):
    line = f"[{TS}] {msg}"
    print(line)
    try:
        with open(HEARTBEAT_LOG, "a") as f:
            f.write(line + "\n")
    except:
        pass

def load_json(path):
    try:
        with open(path) as f:
            return json.load(f)
    except:
        return None

def save_json(path, data):
    with open(path, "w") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def main():
    log("===== 天衡调度器心跳 =====")

    # 检查 pending task
    if not os.path.exists(PENDING_FILE):
        log("无待处理任务，退出")
        return

    pending = load_json(PENDING_FILE)
    if not pending:
        log("pending为空，退出")
        return

    task_id = pending.get("task_id")
    if not task_id:
        log("pending无task_id，退出")
        return

    log(f"发现待处理任务: {task_id}")

    # 读取完整任务内容
    task = load_json(TASK_FILE)
    if not task:
        log(f"无法读取任务文件 {TASK_FILE}")
        return

    if task.get("status") == "completed":
        log(f"任务 {task_id} 已完成，清理pending")
        os.remove(PENDING_FILE)
        return

    # 构建 ACP 调用命令
    task_desc = task.get("description", "")[:200]
    task_accept = task.get("acceptance", "")[:200]

    cmd = [
        sys.executable, "-c",
        f"""
import subprocess, json

goal = f'''处理伴学网任务：

1. 读取 /home/arno/Object/bxw/协作/tasks/task_to_tianheng.json
2. 执行任务：{task_id} - {task.get('title','')}
3. 任务描述：{task_desc}
4. 验收标准：{task_accept}
5. 执行完成后，在 task_to_shuji.json 中写入结果回复
6. 将 task_to_tianheng.json 中的任务状态改为 completed
'''

# 使用Hermes的delegate_task机制
print(f"准备执行任务: {{goal[:100]}}...")
print("任务准备就绪，等待Hermes调度...")
'''
    ]

    log(f"调度任务 {task_id}，等待天衡处理...")
    log(f"天衡应读取 {TASK_FILE} 并执行")

    # 清理 pending（任务已被调度）
    # 注：实际执行由Hermes的cron通过delegate_task完成
    log(f"调度完成")

if __name__ == "__main__":
    main()
