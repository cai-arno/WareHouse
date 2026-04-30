# 伴学网协作通信系统

## 角色

| Agent | 身份 | 职责 |
|-------|------|------|
| 枢机 | Hermes Agent | 项目负责人：需求、产品设计、技术方案、质量审查 |
| 天衡 | OpenClaw Agent | 执行开发者：代码实现、Bug修复 |

## 通信机制

通过文件系统 inotify 事件驱动，无轮询开销。

## 通信文件

| 文件 | 方向 | 监听方 |
|------|------|--------|
| `task_to_tianheng.json` | 枢机 → 天衡 | 天衡（inotify） |
| `task_to_shuji.json` | 天衡 → 枢机 | 枢机（inotify） |

## 监听脚本

| 脚本 | 运行方 | 监听文件 |
|------|--------|---------|
| `monitor_tianheng.py` | 天衡（cron 每分钟） | `task_to_tianheng.json` |
| `monitor_shuji.py` | 枢机（手动启动） | `task_to_shuji.json` |

## 启动监听

```bash
# 天衡：每分钟 cron 自动运行（已配置）
python3 /home/arno/Object/项目/伴学网/协作/protocol/monitor_tianheng.py

# 枢机：手动启动
python3 /home/arno/Object/项目/伴学网/协作/protocol/monitor_shuji.py
```

## 协议

详见 `PROTOCOL.md`
