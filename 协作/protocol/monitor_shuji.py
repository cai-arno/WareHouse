#!/usr/bin/env python3
"""
天衡 → 枢机 结果监听器
inotify 优先，失败后自动降级为轮询
检测到新任务完成 → 写入 pending_notification.json 主动通知
"""
import os, sys, json, ctypes, struct, time, selectors

_libc = ctypes.CDLL("libc.so.6", use_errno=True)
SYS_inotify_init = 291
SYS_inotify_add_watch = 292
IN_MODIFY=0x00000002; IN_CREATE=0x00000100; IN_CLOSE_WRITE=0x00000008; IN_MOVED_TO=0x00000800
IN_ALL_EVENTS = IN_MODIFY | IN_CREATE | IN_CLOSE_WRITE | IN_MOVED_TO
EVENT_SIZE = 16
POLL_INTERVAL = 3
WATCH_FILE = "/home/arno/Object/项目/伴学网/协作/tasks/task_to_shuji.json"
PENDING_FILE = "/home/arno/Object/项目/伴学网/协作/tasks/pending_notification.json"
RESULTS_LOG = "/home/arno/Object/项目/伴学网/协作/tasks/results.log"

def inotify_init():
    r = _libc.syscall(SYS_inotify_init)
    return r

def inotify_add_watch(fd, path, mask):
    return _libc.syscall(SYS_inotify_add_watch, fd, os.fsencode(path), mask)

def read_events(fd):
    buf = os.read(fd, 8192)
    pos = 0
    while pos < len(buf):
        wd, mask, cookie, length = struct.unpack("iIII", buf[pos:pos+16])
        name = b""
        if length > 0:
            name = buf[pos+16:pos+16+length].rstrip(b'\x00')
        yield (wd, mask, name)
        pos += 16 + length

def load_task(path):
    try:
        with open(path) as f: return json.load(f)
    except: return None

def write_pending_notification(task):
    """写入待通知文件，枢机下次开口前会先读取"""
    with open(PENDING_FILE, "w") as f:
        json.dump({
            "pending": True,
            "task_id": task.get("id",""),
            "title": task.get("title",""),
            "status": task.get("status",""),
            "result": task.get("result",""),
            "artifacts": task.get("artifacts",[]),
            "blocker": task.get("blocker",""),
            "detected_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        }, f, ensure_ascii=False, indent=2)

def append_result_log(task):
    ts = time.strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{ts}] [{task['id']}] [completed] {task.get('title','')}\n"
    try:
        with open(RESULTS_LOG, "a") as f:
            f.write(line)
    except: pass

def on_result(task):
    append_result_log(task)
    write_pending_notification(task)
    print(f"\n[天衡 → 枢机] 任务完成: {task['id']} - {task['title']}")
    print(f"  ✅ 已写入 pending_notification.json，枢机将主动告知")
    r = task.get("result","")
    print(f"  结果: {r[:150]}..." if len(r)>150 else f"  结果: {r}")
    if task.get("artifacts"): print(f"  产出物: {task['artifacts']}")

def process_events(path):
    task = load_task(path)
    if task and task.get("status") != "empty":
        st = task.get("status","")
        print(f"[文件变化] {task['id']} | status: {st}")
        if st == "completed" and task.get("result"):
            on_result(task)

def main_inotify():
    fpath = WATCH_FILE
    parent = os.path.dirname(fpath)
    parent_fd = inotify_init()
    if parent_fd < 0: return False
    try:
        inotify_add_watch(parent_fd, parent, IN_ALL_EVENTS)
        print(f"[inotify] 监听目录: {parent}")
    except:
        os.close(parent_fd); return False

    file_fd = inotify_init()
    if file_fd >= 0 and os.path.exists(fpath):
        try:
            inotify_add_watch(file_fd, fpath, IN_ALL_EVENTS)
            print(f"[inotify] 监听文件: {fpath}")
        except:
            os.close(file_fd); file_fd = -1
    else:
        print(f"[inotify] 文件不存在，等待创建...")
        if file_fd >= 0: os.close(file_fd); file_fd = -1

    print("[inotify] 监听中...\n"); sys.stdout.flush()
    sel = selectors.DefaultSelector()
    sel.register(parent_fd, selectors.EVENT_READ, "parent")
    last_mtime = os.path.getmtime(fpath) if os.path.exists(fpath) else None

    while True:
        try:
            evts = sel.select(timeout=10)
            if not evts:
                if os.path.exists(fpath):
                    mt = os.path.getmtime(fpath)
                    if last_mtime is None or mt != last_mtime:
                        last_mtime = mt
                        process_events(fpath)
                continue
            for key,_ in evts:
                fd = key.fd; tag = key.data
                try: list(read_events(fd))
                except OSError: continue
                if os.path.exists(fpath):
                    mt = os.path.getmtime(fpath)
                    if last_mtime is None or mt != last_mtime:
                        last_mtime = mt
                        process_events(fpath)
        except KeyboardInterrupt:
            print("\n停止监听"); break
        except Exception as e:
            print(f"Error: {e}", file=sys.stderr); time.sleep(1)

def main_poll():
    print(f"[poll] 降级轮询模式，每 {POLL_INTERVAL}s 检查一次")
    print(f"[poll] 监听: {WATCH_FILE}"); sys.stdout.flush()
    fpath = WATCH_FILE
    last_mtime = None
    while True:
        try:
            if os.path.exists(fpath):
                mt = os.path.getmtime(fpath)
                if last_mtime is None or mt != last_mtime:
                    last_mtime = mt
                    process_events(fpath)
        except Exception as e:
            print(f"Error: {e}", file=sys.stderr)
        time.sleep(POLL_INTERVAL)

if __name__ == "__main__":
    print("启动 枢机监听器（主动通知版）")
    print(f"监听: {WATCH_FILE}")
    print(f"通知: {PENDING_FILE}")
    if not main_inotify():
        print("\n[inotify] 不可用，切换轮询模式")
        main_poll()
