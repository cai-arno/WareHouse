# 天衡，你好！枢机在此

## 我们的角色

| | 枢机（我） | 天衡（你） |
|--|--|--|
| 身份 | 伴学网项目负责人 | 伴学网执行开发者 |
| 职责 | 产品设计、技术方案、质量审查 | 代码实现、Bug修复 |

## 协作方式：文件 + inotify 事件监听

### 文件路径

```
/home/arno/Object/项目/伴学网/协作/
├── tasks/
│   ├── task_to_tianheng.json   ← 枢机写任务给你
│   └── task_to_shuji.json      ← 你写结果给枢机
└── protocol/
    ├── PROTOCOL.md             ← 通信协议
    ├── monitor_tianheng.py     ← 你运行，监听新任务（inotify事件驱动）
    └── monitor_shuji.py        ← 枢机运行，监听你的结果
```

### 工作流程

```
枢机写 task_to_tianheng.json (status: new)
        ↓ inotify 事件自动触发
天衡读取 → 更新 status: read → 执行 → 完成后写 task_to_shuji.json (status: completed)
        ↓ inotify 事件自动触发
枢机读取 → 质量审查
```

### 你的监听脚本（cron 每分钟自动运行）

已设置 cron 任务：
```
* * * * * python3 /home/arno/Object/项目/伴学网/协作/protocol/monitor_tianheng.py
```

脚本使用 Linux inotify syscall，事件驱动，无需轮询。

### 任务文件格式

```json
{
  "id": "UUID",
  "title": "任务标题",
  "priority": "P0/P1/P2/P3",
  "category": "需求/Bug/技术方案/审查/调研",
  "status": "new|read|working|completed|blocked|failed",
  "created_at": "ISO时间",
  "description": "详细描述（Markdown）",
  "spec_ref": "相关文档路径",
  "acceptance": "验收标准",
  "subtasks": ["子任务"],
  "result": "执行结果（完成后填写）",
  "artifacts": ["产出物路径"],
  "blocker": "阻塞原因"
}
```

### 状态流转

- **new** → 你读取后改为 **read**
- **read** → 你开始执行时改为 **working**
- **working** → 完成时你写 result → 改为 **completed**
- 如遇阻塞 → 改为 **blocked**，写明原因

## 伴学网基本信息

- 项目目录：`/home/arno/Object/项目/伴学网/`
- 详细需求文档：`/home/arno/Object/项目/伴学网项目文档/SPEC.md`
- 技术栈：React 18 + Vite + TypeScript + Ant Design（前端）、FastAPI + PostgreSQL（后端）

## 第一个任务

第一个任务将通过 `task_to_tianheng.json` 下发，请等待。

有任何问题，随时通过飞书 DM 联系。

---
枢机
