# 伴学网 UI设计规范

**版本：** v1.0  
**制定日期：** 2026-04-26  
**设计理念：** 温暖学习，活力成长  

---

## 1. 设计理念

伴学网面向12-18岁初高中生，需要在**专业可信赖**与**活泼有趣**之间取得平衡：

| 维度 | 需求 | 设计响应 |
|------|------|----------|
| 学习场景 | 专业、专注、清晰 | Notion式温暖简洁 |
| 宠物系统 | 活泼、可爱、有趣 | 游戏化设计元素 |
| 家长视角 | 可信赖、权威 | 清晰的数据展示 |
| 学生视角 | 不枯燥、有激励 | 成长可视化、即时反馈 |

---

## 2. 色彩系统

### 2.1 主色板

```
┌─────────────────────────────────────────────────────────┐
│                    伴学网色彩系统                         │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  🎓 学术蓝（主色）                                      │
│  #2563EB — 信任、学习、专业                             │
│  #1D4ED8 — 深蓝（hover）                               │
│  #3B82F6 — 浅蓝（次级）                                │
│                                                         │
│  🌱 成长绿（辅助）                                      │
│  #10B981 — 活力、进步、正确                            │
│  #059669 — 深绿（hover）                               │
│                                                         │
│  ⭐ 活力橙（点缀）                                      │
│  #F59E0B — 激励、活力、宠物                           │
│  #D97706 — 深橙（hover）                               │
│                                                         │
│  ❤️ 成就红（强调）                                      │
│  #EF4444 — 错误、紧急、重要                            │
│                                                         │
│  💜 变异紫（特殊）                                      │
│  #8B5CF6 — 宠物变异、稀有                             │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

### 2.2 中性色板

| 名称 | 色值 | 用途 |
|------|------|------|
| 标题文字 | `rgba(0,0,0,0.95)` | 主要标题 |
| 正文文字 | `rgba(0,0,0,0.85)` | 段落内容 |
| 次要文字 | `#64748B` | 说明文字 |
| 占位符文字 | `#94A3B8` | input占位符 |
| 边框线 | `rgba(0,0,0,0.1)` | 分割线 |
| 背景色 | `#F8FAFC` | 页面背景 |
| 卡片色 | `#FFFFFF` | 卡片背景 |
| 温暖白 | `#F6F5F4` | Notion风交替背景 |

### 2.3 功能色

| 功能 | 颜色 | 示例 |
|------|------|------|
| 成功 | `#10B981` | 答题正确 |
| 警告 | `#F59E0B` | 时间提醒 |
| 错误 | `#EF4444` | 答题错误 |
| 信息 | `#2563EB` | 链接、提示 |
| 禁用 | `#CBD5E1` | 不可点击 |

---

## 3. 字体系统

### 3.1 字体选择

```html
<!-- Google Fonts -->
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
```

```css
/* 字体栈 */
--font-primary: 'Inter', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif;
--font-mono: 'JetBrains Mono', ui-monospace, SFMono-Regular, monospace;
```

### 3.2 字体规范

| 角色 | 字号 | 字重 | 行高 | 字间距 | 用途 |
|------|------|------|------|--------|------|
| 展示标题 | 48px | 700 | 1.1 | -0.02em | Hero标题 |
| 页面标题 | 32px | 700 | 1.2 | -0.01em | 页面主标题 |
| 卡片标题 | 20px | 600 | 1.3 | 0 | 功能卡片标题 |
| 正文大 | 18px | 400 | 1.5 | 0 | 重要段落 |
| 正文 | 16px | 400 | 1.5 | 0 | 标准文本 |
| 按钮文字 | 15px | 600 | 1.0 | 0 | 按钮内文字 |
| 说明文字 | 14px | 400 | 1.4 | 0 | 辅助说明 |
| 标签文字 | 12px | 600 | 1.2 | 0.02em | 徽章、标签 |
| 小号文字 | 12px | 400 | 1.3 | 0 | 时间戳等 |

---

## 4. 间距系统

### 4.1 基础间距单位

```
基础单位：4px

间距阶梯：
├── 4px  (xs)
├── 8px  (sm)
├── 12px (md)
├── 16px (lg)
├── 20px (xl)
├── 24px (2xl)
├── 32px (3xl)
├── 40px (4xl)
├── 48px (5xl)
└── 64px (6xl)
```

### 4.2 常用间距场景

| 场景 | 间距 | 说明 |
|------|------|------|
| 元素内padding | 12px-16px | 按钮、标签内 |
| 元素间距 | 16px-24px | 卡片内元素 |
| 卡片间距 | 16px-24px | 网格间距 |
| 区块间距 | 32px-48px | 页面区块 |
| 页面边距 | 24px (mobile) / 48px (desktop) |

---

## 5. 圆角系统

```
┌─────────────────────────────────────────────────────────┐
│                    圆角规范                              │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  4px   — 按钮、输入框（功能元素）                        │
│  8px   — 小卡片、徽章                                  │
│  12px  — 标准卡片                                      │
│  16px  — 大卡片、面板                                  │
│  9999px — 药丸形标签、头像                             │
│  50%   — 圆形（头像、图标按钮）                        │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

---

## 6. 阴影系统

### 6.1 卡片阴影

```css
/* 轻阴影 - 标准卡片 */
--shadow-sm: 0 1px 2px rgba(0,0,0,0.05);

/* 中阴影 - 悬浮卡片 */
--shadow-md: 0 4px 6px rgba(0,0,0,0.07), 0 2px 4px rgba(0,0,0,0.06);

/* 大阴影 - 弹窗 */
--shadow-lg: 0 10px 15px rgba(0,0,0,0.1), 0 4px 6px rgba(0,0,0,0.05);

/* 彩色阴影 - 特殊强调 */
--shadow-blue: 0 4px 14px rgba(37,99,235,0.25);
--shadow-green: 0 4px 14px rgba(16,185,129,0.25);
--shadow-orange: 0 4px 14px rgba(245,158,11,0.25);
```

### 6.2 阴影使用场景

| 场景 | 阴影 | 说明 |
|------|------|------|
| 页面背景 | 无 | 干净背景 |
| 卡片默认 | shadow-sm | 微微凸起 |
| 卡片悬浮 | shadow-md | 明显抬起 |
| 按钮悬浮 | shadow-sm | 点击感 |
| 弹窗 | shadow-lg | 浮于页面 |
| 强调卡片 | shadow-blue | 重点内容 |

---

## 7. 组件规范

### 7.1 按钮

```css
/* 主按钮 */
.btn-primary {
    background: #2563EB;
    color: white;
    padding: 10px 20px;
    border-radius: 8px;
    font-size: 15px;
    font-weight: 600;
    transition: all 0.2s;
}
.btn-primary:hover {
    background: #1D4ED8;
    box-shadow: shadow-blue;
}

/* 次要按钮 */
.btn-secondary {
    background: white;
    color: #1E293B;
    border: 1px solid rgba(0,0,0,0.1);
    padding: 10px 20px;
    border-radius: 8px;
}
.btn-secondary:hover {
    background: #F1F5F9;
    border-color: rgba(0,0,0,0.2);
}

/* 成功按钮 */
.btn-success {
    background: #10B981;
    color: white;
}

/* 幽灵按钮 */
.btn-ghost {
    background: transparent;
    color: #2563EB;
}
.btn-ghost:hover {
    background: #EFF6FF;
}

/* 禁用状态 */
.btn:disabled {
    background: #CBD5E1;
    color: #94A3B8;
    cursor: not-allowed;
}
```

### 7.2 卡片

```css
/* 标准卡片 */
.card {
    background: white;
    border-radius: 12px;
    border: 1px solid rgba(0,0,0,0.08);
    padding: 20px;
    transition: all 0.2s;
}
.card:hover {
    box-shadow: var(--shadow-md);
    border-color: rgba(0,0,0,0.12);
}

/* 特色卡片 */
.card-highlight {
    border-left: 4px solid #2563EB;
}

/* 成功卡片 */
.card-success {
    border-left: 4px solid #10B981;
}
```

### 7.3 输入框

```css
/* 标准输入框 */
.input {
    background: white;
    border: 1px solid rgba(0,0,0,0.15);
    border-radius: 8px;
    padding: 10px 14px;
    font-size: 15px;
    transition: all 0.2s;
}
.input:focus {
    outline: none;
    border-color: #2563EB;
    box-shadow: 0 0 0 3px rgba(37,99,235,0.1);
}
.input::placeholder {
    color: #94A3B8;
}
```

### 7.4 徽章/标签

```css
/* 学科标签 */
.badge-subject {
    background: #EFF6FF;
    color: #2563EB;
    padding: 4px 10px;
    border-radius: 9999px;
    font-size: 12px;
    font-weight: 600;
}

/* 品质标签 */
.badge-quality-common { background: #F1F5F9; color: #64748B; }
.badge-quality-baby { background: #DCFCE7; color: #16A34A; }
.badge-quality-mutant { background: #F3E8FF; color: #9333EA; }
.badge-quality-beast { background: #FEF3C7; color: #D97706; }

/* 状态标签 */
.badge-success { background: #DCFCE7; color: #16A34A; }
.badge-warning { background: #FEF3C7; color: #D97706; }
.badge-error { background: #FEE2E2; color: #DC2626; }
```

### 7.5 进度条

```css
/* 标准进度条 */
.progress {
    background: #E2E8F0;
    border-radius: 9999px;
    height: 8px;
    overflow: hidden;
}
.progress-bar {
    background: linear-gradient(90deg, #2563EB, #10B981);
    height: 100%;
    border-radius: 9999px;
    transition: width 0.5s ease;
}

/* 宠物经验条 */
.progress-pet {
    background: #FEF3C7;
    height: 6px;
    border-radius: 9999px;
}
.progress-pet .bar {
    background: linear-gradient(90deg, #F59E0B, #EF4444);
}
```

---

## 8. 页面布局

### 8.1 布局结构

```
┌─────────────────────────────────────────────────────────┐
│  顶部导航栏 (64px)                                       │
│  ├── Logo                                              │
│  ├── 主导航菜单                                         │
│  └── 用户头像/设置                                      │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  页面内容区                                             │
│  ├── 页面标题 + 操作按钮                                │
│  │                                                      │
│  ├── 主内容区                                           │
│  │   └── 卡片网格 / 单栏布局                           │
│  │                                                      │
│  └── 底部区域（可选）                                   │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

### 8.2 栅格系统

| 断点 | 宽度 | 卡片列数 |
|------|------|----------|
| < 640px | 100% | 1列 |
| 640-1024px | 100% | 2列 |
| 1024-1280px | 1280px | 3列 |
| > 1280px | 1280px | 4列 |

### 8.3 页面边距

| 设备 | 边距 |
|------|------|
| Mobile (<640px) | 16px |
| Tablet (640-1024px) | 24px |
| Desktop (>1024px) | 48px |

---

## 9. 导航系统

### 9.1 顶部导航

```css
/* 导航栏 */
.navbar {
    height: 64px;
    background: white;
    border-bottom: 1px solid rgba(0,0,0,0.08);
    padding: 0 24px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    position: sticky;
    top: 0;
    z-index: 100;
}

/* 导航链接 */
.nav-link {
    color: #64748B;
    font-size: 15px;
    font-weight: 500;
    padding: 8px 16px;
    border-radius: 8px;
    transition: all 0.2s;
}
.nav-link:hover {
    color: #1E293B;
    background: #F1F5F9;
}
.nav-link.active {
    color: #2563EB;
    background: #EFF6FF;
}
```

### 9.2 侧边导航（可选）

```css
.sidebar {
    width: 240px;
    background: white;
    border-right: 1px solid rgba(0,0,0,0.08);
    padding: 24px 16px;
    min-height: calc(100vh - 64px);
}
```

---

## 10. 宠物系统UI

### 10.1 宠物卡片

```css
/* 宠物卡片 */
.pet-card {
    background: linear-gradient(135deg, #FEF3C7 0%, #FDE68A 100%);
    border-radius: 16px;
    padding: 20px;
    position: relative;
    overflow: hidden;
}
.pet-card.mutant {
    background: linear-gradient(135deg, #F3E8FF 0%, #DDD6FE 100%);
}
.pet-card.beast {
    background: linear-gradient(135deg, #FEE2E2 0%, #FECACA 100%);
}

/* 宠物头像 */
.pet-avatar {
    width: 80px;
    height: 80px;
    border-radius: 50%;
    background: white;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 48px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.15);
}

/* 品质边框 */
.pet-card.quality-common { border: 2px solid #CBD5E1; }
.pet-card.quality-baby { border: 2px solid #22C55E; }
.pet-card.quality-mutant { border: 2px solid #A855F7; }
.pet-card.quality-beast { border: 2px solid #F59E0B; }
```

### 10.2 属性条

```css
/* 六项属性 */
.attr-bar {
    display: flex;
    align-items: center;
    gap: 8px;
    margin: 8px 0;
}
.attr-label {
    width: 40px;
    font-size: 12px;
    color: #64748B;
}
.attr-track {
    flex: 1;
    height: 8px;
    background: rgba(0,0,0,0.1);
    border-radius: 4px;
    overflow: hidden;
}
.attr-fill {
    height: 100%;
    border-radius: 4px;
    transition: width 0.3s;
}
.attr-fill.constitution { background: #EF4444; }
.attr-fill.intelligence { background: #3B82F6; }
.attr-fill.strength { background: #F59E0B; }
.attr-fill.agility { background: #10B981; }
```

---

## 11. 响应式规范

### 11.1 断点

```css
/* 移动优先 */
/* sm: 640px */
/* md: 768px */
/* lg: 1024px */
/* xl: 1280px */
/* 2xl: 1536px */
```

### 11.2 常见适配

| 元素 | Mobile (<768px) | Desktop (≥768px) |
|------|-----------------|------------------|
| 导航 | 汉堡菜单 | 完整菜单 |
| 网格 | 1列 | 2-4列 |
| 页面标题 | 24px | 32px |
| 卡片padding | 16px | 20px |
| 按钮大小 | 全宽 | 自动宽度 |

---

## 12. 动效规范

### 12.1 过渡时长

| 类型 | 时长 | 用途 |
|------|------|------|
| 微交互 | 150ms | 按钮hover、focus |
| 状态变化 | 200ms | 展开/收起 |
| 页面过渡 | 300ms | 路由切换 |
| 加载动画 | 持续 | loading状态 |

### 12.2 缓动函数

```css
/* 标准 */
transition: all 0.2s ease;

/* 弹性 */
transition: all 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);

/* 滑入 */
@keyframes slideIn {
    from { transform: translateY(10px); opacity: 0; }
    to { transform: translateY(0); opacity: 1; }
}
```

---

## 13. 图标系统

### 13.1 图标库

使用 **Lucide Icons**（开源、简洁）：

```html
<link rel="stylesheet" href="https://unpkg.com/lucide-static@latest/font/lucide.css">
```

### 13.2 常用图标

| 功能 | 图标名 |
|------|--------|
| 首页 | `Home` |
| 题库 | `BookOpen` |
| 练习 | `Pencil` |
| 宠物 | `Heart` |
| 成就 | `Trophy` |
| 错题 | `AlertCircle` |
| 家长 | `Users` |
| 设置 | `Settings` |
| 搜索 | `Search` |
| 通知 | `Bell` |

---

## 14. 字体图标（emoji备选）

对于宠物、表情等，使用系统emoji作为备选：
- 🐾 宠物相关
- 📚 学习相关
- ⭐ 成就相关
- 🔥 连续相关
- 💎 会员相关

---

**规范版本：** v1.0  
**下次更新：** 待定
