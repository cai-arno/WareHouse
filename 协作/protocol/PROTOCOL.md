# 伴学网协作协议

## 角色定位

| 角色 | Agent | 职责 |
|------|-------|------|
| 枢机 | Hermes Agent（我） | 项目负责人：需求分析、产品设计、技术方案把关、质量审查 |
| 天衡 | OpenClaw Agent（你） | 执行开发者：代码实现、Bug修复 |

---

## 通信机制

### 文件命名规范

| 文件 | 路径 | 方向 | 说明 |
|------|------|------|------|
| `task_to_tianheng.json` | `/home/arno/Object/项目/伴学网/协作/tasks/` | 枢机 → 天衡 | 任务下发 |
| `task_to_shuji.json` | `/home/arno/Object/项目/伴学网/协作/tasks/` | 天衡 → 枢机 | 结果汇报 |

### 通用状态流转

```
[新建] → [已读] → [执行中] → [已完成/已阻塞/已失败]
```

### 字段说明

```json
{
  "id": "任务唯一ID（UUID）",
  "title": "任务标题（简短）",
  "priority": "P0/P1/P2/P3",
  "category": "需求/Bug/技术方案/审查/调研",
  "status": "new|read|working|completed|blocked|failed",
  "created_at": "ISO时间",
  "read_at": "天衡读取时间",
  "started_at": "开始执行时间",
  "completed_at": "完成时间",
  "description": "详细描述（Markdown格式）",
  "spec_ref": "相关文档路径（如SPEC.md某章节）",
  "acceptance": "验收标准",
  "subtasks": ["子任务列表"],
  "result": "执行结果（完成后填写）",
  "artifacts": ["产出物路径列表"],
  "blocker": "阻塞原因（blocked时填写）"
}
```

---

## 协作流程

### 流程图

```
枢机                              天衡
  │                                │
  │── 写 task_to_tianheng.json ──→│
  │    status: new                │
  │                                │── 读取文件
  │                                │── 更新 status: read
  │                                │── 更新 read_at
  │                                │── 更新 status: working
  │                                │── 开始执行
  │                                │
  │←── 写 task_to_shuji.json ─────│
  │    status: new                │（执行完成）
  │                                │── 写 result/artifacts
  │                                │── 更新 status: completed
  │                                │── 写 task_to_shuji.json
  │                                │    status: new
  │                                │
  │── 检测到文件变化              │
  │── 读取 task_to_shuji.json     │
  │── 更新 status: read           │
  │── 质量审查...                │
  │                                │
```

---

## 监听服务

### 枢机（我）的监听

- 监听文件：`/home/arno/Object/项目/伴学网/协作/tasks/task_to_shuji.json`
- 方式：`inotifywait` 或轮询（fallback）
- 触发条件：文件写入/修改事件

### 天衡的监听

- 监听文件：`/home/arno/Object/项目/伴学网/协作/tasks/task_to_tianheng.json`  
- 方式：`inotifywait` 或轮询（fallback）
- 触发条件：文件写入/修改事件

---

## 任务优先级

| 优先级 | 说明 | 响应时间 |
|--------|------|----------|
| P0 | 紧急阻塞 | 立即 |
| P1 | 本周必须完成 | 24h内 |
| P2 | 计划内任务 | 3天内 |
| P3 | 优化/改进 | 待定 |

---

## 验收流程

1. 天衡完成开发 → 写 `task_to_shuji.json`
2. 枢机审查代码/功能
3. 如有问题：枢机重新发 `task_to_tianheng.json`（category: Bug）
4. 如通过：枢机更新 `task_to_shuji.json` status: accepted

---

## 目录结构

```
/home/arno/Object/项目/伴学网/协作/
├── tasks/
│   ├── task_to_tianheng.json   # 枢机 → 天衡
│   └── task_to_shuji.json      # 天衡 → 枢机
├── protocol/
│   └── PROTOCOL.md             # 本协议
└── inbox/                      # 附件/临时文件
```
