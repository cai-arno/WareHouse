#!/usr/bin/env python3
"""
每5分钟检查一次 task_to_tianheng.json
发现 status=new 的未处理任务 → 通过 OpenClaw agent 立即唤醒天衡
"""
import json, time, subprocess
from pathlib import Path

WATCH_FILE = Path("/home/arno/Object/项目/伴学网/协作/tasks/task_to_tianheng.json")
OPS_LOG = Path("/home/arno/Object/项目/伴学网/协作/tasks/operations.log")
STATE_FILE = Path("/home/arno/Object/项目/伴学网/协作/tasks/.task_checker_last_alert")

def log(msg):
    ts = time.strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{ts}] [task_checker] {msg}"
    print(line, flush=True)
    with open("/home/arno/Object/项目/伴学网/协作/tasks/tianheng.log", "a") as f:
        f.write(line + "\n")

def get_last_alerted_id():
    try:
        return STATE_FILE.read_text().strip()
    except FileNotFoundError:
        return None

def set_last_alerted_id(task_id):
    STATE_FILE.write_text(task_id)

def send_alert(task):
    """通过 openclaw agent 命令触发一次 agent 唤醒"""
    task_id = task["id"]
    title = task["title"]
    priority = task["priority"]
    acceptance = task.get("acceptance", "")[:200]

    # 构造唤醒消息
    alert_msg = (
        f"🔔 【新任务待处理】\n"
        f"任务ID：{task_id}\n"
        f"标题：{title}\n"
        f"优先级：{priority}\n"
        f"验收标准：{acceptance}\n"
        f"请立即执行，完成后更新 task_to_shuji.json"
    )

    try:
        # 通过 openclaw agents send 发送到 main session
        result = subprocess.run(
            [
                "openclaw", "agents", "send",
                "--session", "agent:main:main",
                "--message", alert_msg
            ],
            capture_output=True,
            text=True,
            timeout=30
        )
        log(f"Alert sent via openclaw agents send: {result.returncode}")
        if result.stdout:
            log(f"stdout: {result.stdout[:200]}")
        if result.stderr:
            log(f"stderr: {result.stderr[:200]}")
    except Exception as e:
        log(f"Failed to send alert: {e}")

def check():
    if not WATCH_FILE.exists():
        return

    try:
        with open(WATCH_FILE) as f:
            task = json.load(f)
    except json.JSONDecodeError:
        return

    if task.get("status") != "new":
        return

    task_id = task.get("id", "unknown")
    last_alerted = get_last_alerted_id()

    if task_id == last_alerted:
        log(f"Task {task_id} already alerted, skipping")
        return

    log(f"New task detected: {task_id} - sending alert")
    send_alert(task)
    set_last_alerted_id(task_id)

if __name__ == "__main__":
    check()
