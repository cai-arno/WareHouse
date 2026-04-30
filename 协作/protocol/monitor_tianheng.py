#!/usr/bin/env python3
"""
枢机 → 天衡 任务监听器（systemd 服务持续运行版）
监听 task_to_tianheng.json 文件变化，检测到新任务（status=new）后通知执行
基于文件 mtime + 文件内容 hash 检测变化，不依赖内存状态
"""
import os, sys, json, time, hashlib
from pathlib import Path

WATCH_FILE = Path("/home/arno/Object/bxw/协作/tasks/task_to_tianheng.json")
STATE_FILE = Path("/home/arno/Object/bxw/协作/tasks/.tianheng_last_hash")
LOG_FILE = Path("/home/arno/Object/bxw/协作/tasks/tianheng.log")
HEARTBEAT_FILE = Path("/home/arno/Object/bxw/协作/tasks/.pending_task")


def log(msg):
    ts = time.strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{ts}] {msg}"
    print(line, flush=True)
    try:
        with open(LOG_FILE, "a") as f:
            f.write(line + "\n")
    except Exception:
        pass


def file_hash(path):
    """返回文件内容的 MD5 hash"""
    with open(path) as f:
        return hashlib.md5(f.read().encode()).hexdigest()


def load_task(path):
    try:
        with open(path) as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return None


def read_last_hash():
    try:
        return STATE_FILE.read_text().strip()
    except FileNotFoundError:
        return None


def write_last_hash(h):
    STATE_FILE.write_text(h)


PENDING_FILE = Path("/home/arno/Object/bxw/协作/tasks/.pending_task")


def on_new_task(task):
    log(f"[NEW TASK] id={task['id']} title={task['title']} priority={task['priority']}")
    log(f"  description: {task.get('description','')[:100]}")
    log(f"  acceptance: {task.get('acceptance','')[:100]}")
    log("请执行任务，完成后更新 task_to_shuji.json")

    # 方式1：写入 HEARTBEAT.md，下次心跳（≤30分钟）触发
    try:
        entry = (
            f"\n## 🔔 新任务待处理 [{task['id']}]\n"
            f"- 标题：{task['title']}\n"
            f"- 优先级：{task['priority']}\n"
            f"- acceptance：{task.get('acceptance','')}\n"
        )
        with open(HEARTBEAT_FILE, "a") as f:
            f.write(entry)
        log(f"Wrote to HEARTBEAT.md")
    except Exception as e:
        log(f"HEARTBEAT write error: {e}")

    # 方式2：写入 pending task 文件，我每次回复用户消息前都会检查
    try:
        with open(PENDING_FILE, "w") as f:
            json.dump({
                "task_id": task["id"],
                "title": task["title"],
                "priority": task["priority"],
                "acceptance": task.get("acceptance", ""),
                "description": task.get("description", ""),
                "detected_at": time.strftime("%Y-%m-%d %H:%M:%S"),
            }, f, ensure_ascii=False)
        log(f"Wrote pending task to {PENDING_FILE}")
    except Exception as e:
        log(f"PENDING_FILE write error: {e}")



def main():
    log("Monitor started (persistent mode, hash-based)")

    last_hash = read_last_hash()
    log(f"Last hash: {last_hash or '(none)'}")

    while True:
        try:
            if not WATCH_FILE.exists():
                time.sleep(3)
                continue

            current_hash = file_hash(WATCH_FILE)

            if current_hash != last_hash:
                task = load_task(WATCH_FILE)
                if task:
                    status = task.get("status", "")
                    if status == "new":
                        log(f"Detected new/updated task: {task['id']} (status={status})")
                        write_last_hash(current_hash)
                        last_hash = current_hash
                        on_new_task(task)
                    else:
                        # 文件变了但状态不是 new，记录一下
                        log(f"File changed: {task['id']} status={status}")
                        write_last_hash(current_hash)
                        last_hash = current_hash

        except Exception as e:
            log(f"Error: {e}")

        time.sleep(3)


if __name__ == "__main__":
    main()
