# 伴学网 UI 组件库规范

> 本文档定义伴学网所有复用组件的 HTML/CSS 结构，供前端开发使用。
> 版本 v1.0 | 更新日期 2026-04-27 | 维护者：枢机

---

## 一、设计规范

### 1.1 颜色系统

```css
/* 主色 */
--primary:     #2563EB   /* 品牌蓝 - 主按钮/链接/强调 */
--primary-dark: #1D4ED8   /* 深蓝 - 按钮悬停 */
--primary-bg:   #EFF6FF   /* 浅蓝 - 背景/徽章 */
--primary-light:#60A5FA   /* 亮蓝 - 图表渐变 */

/* 辅助色 */
--success:     #10B981   /* 绿色 - 成功/完成/通过 */
--success-bg:  #DCFCE7   /* 浅绿 - 成功背景 */
--warning:     #F59E0B   /* 橙色 - 警告/进行中 */
--warning-bg:  #FEF3C7   /* 浅橙 - 警告背景 */
--error:       #EF4444   /* 红色 - 错误/危险/删除 */
--error-bg:    #FEE2E2   /* 浅红 - 错误背景 */
--purple:      #8B5CF6   /* 紫色 - VIP/成就 */
--purple-bg:   #F3E8FF   /* 浅紫 */
--cyan:        #06B6D4   /* 青色 - 信息 */

/* 文字色 */
--text-dark:    rgba(0,0,0,0.95)  /* 主文字 - 标题/正文 */
--text-body:    rgba(0,0,0,0.85)  /* 正文 - 段落 */
--text-muted:   #64748B            /* 次要 - 描述文字 */
--text-placeholder: #94A3B8        /* 占位 - input提示 */

/* 边框 */
--border:       rgba(0,0,0,0.1)   /* 默认边框 */
--border-light: rgba(0,0,0,0.05)  /* 浅边框 */

/* 背景 */
--bg:           #F8FAFC   /* 页面背景 */
--bg-white:     #FFFFFF   /* 卡片背景 */
--bg-warm:      #F6F5F4   /* 悬停背景/分隔线 */

/* 阴影 */
--shadow-sm: 0 1px 2px rgba(0,0,0,0.05);
--shadow-md: 0 4px 6px rgba(0,0,0,0.07), 0 2px 4px rgba(0,0,0,0.06);
--shadow-lg: 0 10px 15px rgba(0,0,0,0.1);
--shadow-blue: 0 4px 14px rgba(37,99,235,0.25);

/* 圆角 */
--radius-sm: 4px;   /* 小标签 */
--radius:    8px;   /* 按钮/输入框/小卡片 */
--radius-lg: 12px;   /* 大卡片/面板 */
--radius-xl: 16px;   /* 模态框/大容器 */
--radius-full: 9999px; /* 胶囊/圆形 */
```

### 1.2 字体

```css
font-family: 'Inter', system-ui, -apple-system, sans-serif;
/* Google Fonts: https://fonts.google.com/specimen/Inter */
```

### 1.3 图标规范

使用 Emoji 为主，确保跨平台一致性。常用 Emoji 对照：

| 含义 | Emoji | 用途 |
|------|-------|------|
| 首页 | 🏠 | 导航 |
| 题库 | 📝 | 导航 |
| 宠物 | 🐹 | 导航 |
| 个人 | 👤 | 导航 |
| 通知 | 🔔 | 导航图标 |
| 设置 | ⚙️ | 导航图标 |
| 返回 | ← → | 链接 |
| 添加 | + | 按钮 |
| 成功 | ✓ | 完成状态 |
| 错误 | ✗ | 错误状态 |
| 加载 | ⏳ | 加载中 |
| 星星 | ⭐ ★ ☆ | 评分/成就 |
| VIP | ⭐ | 会员标识 |

---

## 二、通用组件

### 2.1 导航栏 Navbar（学生端）

```html
<!-- 固定顶部，高度64px -->
<nav class="navbar">
    <a href="student-home.html" class="navbar-brand">
        <div class="navbar-brand-icon">📚</div>
        <span>伴学网</span>
    </a>
    <div class="navbar-menu">
        <a href="student-home.html" class="nav-link">🏠 学习首页</a>
        <a href="practice.html" class="nav-link">📝 题库</a>
        <a href="pet-center.html" class="nav-link">🐹 宠物</a>
        <a href="profile.html" class="nav-link active">👤 个人中心</a>
    </div>
    <div class="navbar-actions">
        <button class="navbar-icon-btn">🔔</button>
        <div class="user-avatar">林</div>
    </div>
</nav>
```

```css
/* 关键样式 */
.navbar { height: 64px; background: var(--bg-white); border-bottom: 1px solid var(--border); position: sticky; top: 0; z-index: 100; }
.navbar-brand { font-size: 20px; font-weight: 700; color: var(--primary); }
.navbar-brand-icon { width: 36px; height: 36px; background: linear-gradient(135deg, var(--primary), var(--success)); border-radius: var(--radius); }
.nav-link { padding: 8px 16px; border-radius: var(--radius); font-size: 15px; font-weight: 500; color: var(--text-muted); transition: all 0.2s; }
.nav-link:hover { color: var(--text-dark); background: var(--bg-warm); }
.nav-link.active { color: var(--primary); background: var(--primary-bg); }
.user-avatar { width: 40px; height: 40px; border-radius: 50%; background: linear-gradient(135deg, var(--primary), var(--purple)); color: white; font-weight: 600; cursor: pointer; }
.navbar-icon-btn { width: 40px; height: 40px; border-radius: var(--radius); border: none; background: transparent; cursor: pointer; font-size: 20px; }
```

### 2.2 底部 TabBar（学生端移动端）

```html
<div class="tabbar">
    <a href="student-home.html" class="tabbar-item active">
        <span class="tabbar-icon">🏠</span>
        <span class="tabbar-label">首页</span>
    </a>
    <a href="practice.html" class="tabbar-item">
        <span class="tabbar-icon">📝</span>
        <span class="tabbar-label">题库</span>
    </a>
    <a href="pet-center.html" class="tabbar-item">
        <span class="tabbar-icon">🐹</span>
        <span class="tabbar-label">宠物</span>
    </a>
    <a href="profile.html" class="tabbar-item">
        <span class="tabbar-icon">👤</span>
        <span class="tabbar-label">我的</span>
    </a>
</div>
```

```css
.tabbar { position: fixed; bottom: 0; left: 0; right: 0; height: 60px; background: var(--bg-white); border-top: 1px solid var(--border); display: flex; z-index: 100; padding-bottom: env(safe-area-inset-bottom); }
.tabbar-item { flex: 1; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2px; text-decoration: none; color: var(--text-muted); }
.tabbar-item.active { color: var(--primary); }
.tabbar-icon { font-size: 22px; }
.tabbar-label { font-size: 11px; font-weight: 500; }
```

### 2.3 卡片 Card

```html
<div class="card">
    <div class="card-header">
        <h3 class="card-title">📦 卡片标题</h3>
        <button class="btn btn-primary btn-sm">操作</button>
    </div>
    <div class="card-body">
        <!-- 内容 -->
    </div>
</div>
```

```css
.card { background: var(--bg-white); border-radius: var(--radius-lg); border: 1px solid var(--border); overflow: hidden; }
.card-header { display: flex; align-items: center; justify-content: space-between; padding: 16px 20px; border-bottom: 1px solid var(--border-light); }
.card-title { font-size: 15px; font-weight: 700; color: var(--text-dark); }
.card-body { padding: 20px; }
```

### 2.4 徽章 Badge

```html
<span class="badge badge-success">已完成</span>
<span class="badge badge-warning">进行中</span>
<span class="badge badge-error">失败</span>
<span class="badge badge-primary">新</span>
<span class="badge badge-gray">草稿</span>
```

```css
.badge { display: inline-flex; padding: 2px 8px; border-radius: var(--radius-full); font-size: 11px; font-weight: 600; }
.badge-success { background: var(--success-bg); color: var(--success); }
.badge-warning { background: var(--warning-bg); color: var(--warning); }
.badge-error { background: var(--error-bg); color: var(--error); }
.badge-primary { background: var(--primary-bg); color: var(--primary); }
.badge-gray { background: var(--bg); color: var(--text-muted); }
```

### 2.5 按钮 Button

```html
<button class="btn btn-primary">主按钮</button>
<button class="btn btn-secondary">次要按钮</button>
<button class="btn btn-success">成功</button>
<button class="btn btn-danger">危险</button>
<button class="btn btn-sm">小按钮</button>
<button class="btn btn-secondary" disabled>禁用</button>
```

```css
.btn { padding: 8px 16px; border-radius: var(--radius); font-size: 14px; font-weight: 600; border: none; cursor: pointer; transition: all 0.15s; display: inline-flex; align-items: center; gap: 6px; }
.btn-primary { background: var(--primary); color: white; }
.btn-primary:hover { background: var(--primary-dark); box-shadow: var(--shadow-blue); }
.btn-secondary { background: var(--bg-warm); color: var(--text-dark); border: 1px solid var(--border); }
.btn-secondary:hover { background: var(--bg); }
.btn-success { background: var(--success); color: white; }
.btn-danger { background: var(--error); color: white; }
.btn-sm { padding: 4px 10px; font-size: 12px; }
.btn:disabled { opacity: 0.5; cursor: not-allowed; }
```

### 2.6 头像 Avatar

```html
<!-- 字母头像 -->
<div class="avatar">林</div>

<!-- 渐变背景（随机配色） -->
<div class="avatar gradient-blue-purple">林</div>
<div class="avatar gradient-green-cyan">王</div>
```

```css
.avatar { width: 40px; height: 40px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 16px; font-weight: 600; color: white; background: linear-gradient(135deg, var(--primary), var(--purple)); cursor: pointer; flex-shrink: 0; }
/* 尺寸变体 */
.avatar.sm { width: 28px; height: 28px; font-size: 12px; }
.avatar.lg { width: 56px; height: 56px; font-size: 22px; }
.avatar.xl { width: 80px; height: 80px; font-size: 32px; }
/* 渐变变体 */
.avatar.gradient-green-cyan { background: linear-gradient(135deg, var(--success), var(--cyan)); }
.avatar.gradient-orange-red { background: linear-gradient(135deg, var(--warning), var(--error)); }
```

### 2.7 开关 Toggle

```html
<div class="toggle" onclick="this.classList.toggle('active')"></div>
<div class="toggle active"></div>
```

```css
.toggle { width: 40px; height: 22px; background: #CBD5E1; border-radius: var(--radius-full); position: relative; cursor: pointer; transition: background 0.2s; display: inline-block; }
.toggle.active { background: var(--success); }
.toggle::after { content: ''; position: absolute; top: 2px; left: 2px; width: 18px; height: 18px; background: white; border-radius: 50%; transition: transform 0.2s; box-shadow: 0 1px 3px rgba(0,0,0,0.2); }
.toggle.active::after { transform: translateX(18px); }
```

### 2.8 进度条 Progress Bar

```html
<div class="progress-bar">
    <div class="progress-fill" style="width: 75%;"></div>
</div>
```

```css
.progress-bar { height: 8px; background: #E2E8F0; border-radius: var(--radius-full); overflow: hidden; }
.progress-fill { height: 100%; background: var(--primary); border-radius: var(--radius-full); transition: width 0.3s; }
/* 彩色变体 */
.progress-fill.success { background: var(--success); }
.progress-fill.warning { background: var(--warning); }
.progress-fill.gold { background: linear-gradient(90deg, var(--warning), #F97316); }
```

### 2.9 模态框 Modal

```html
<div class="modal-overlay" id="myModal">
    <div class="modal">
        <div class="modal-header">
            <h3 class="modal-title">标题</h3>
            <button class="modal-close" onclick="closeModal('myModal')">×</button>
        </div>
        <div class="modal-body">
            <!-- 内容 -->
        </div>
        <div class="modal-footer">
            <button class="btn btn-secondary" onclick="closeModal('myModal')">取消</button>
            <button class="btn btn-primary" onclick="confirmAndClose('myModal')">确定</button>
        </div>
    </div>
</div>
```

```js
function openModal(id) { document.getElementById(id).classList.add('active'); document.body.style.overflow = 'hidden'; }
function closeModal(id) { document.getElementById(id).classList.remove('active'); document.body.style.overflow = ''; }
// ESC 关闭
document.addEventListener('keydown', e => { if (e.key === 'Escape') document.querySelectorAll('.modal-overlay.active').forEach(m => m.classList.remove('active')); });
```

### 2.10 Tabs 标签页

```html
<div class="tabs">
    <button class="tab active">全部</button>
    <button class="tab">数学</button>
    <button class="tab">物理</button>
</div>
```

```css
.tabs { display: flex; gap: 4px; background: var(--bg-white); border: 1px solid var(--border); border-radius: var(--radius); padding: 4px; width: fit-content; }
.tab { padding: 8px 20px; border-radius: var(--radius-sm); font-size: 14px; font-weight: 500; color: var(--text-muted); background: transparent; border: none; cursor: pointer; transition: all 0.2s; }
.tab:hover { color: var(--text-dark); }
.tab.active { background: var(--primary); color: white; }
```

### 2.11 表单输入框

```html
<div class="form-group">
    <label class="form-label">用户名</label>
    <input type="text" class="form-input" placeholder="请输入用户名">
</div>
<div class="form-group">
    <label class="form-label">简介</label>
    <textarea class="form-textarea" placeholder="请输入简介"></textarea>
</div>
<div class="form-group">
    <label class="form-label">状态</label>
    <select class="form-select">
        <option>启用</option>
        <option>禁用</option>
    </select>
</div>
```

```css
.form-group { margin-bottom: 16px; }
.form-label { display: block; font-size: 13px; font-weight: 600; color: var(--text-dark); margin-bottom: 6px; }
.form-input, .form-select, .form-textarea { width: 100%; padding: 8px 12px; border: 1px solid var(--border); border-radius: var(--radius); font-size: 14px; font-family: var(--font); color: var(--text-dark); background: var(--bg-white); transition: border-color 0.15s; }
.form-input:focus, .form-select:focus, .form-textarea:focus { outline: none; border-color: var(--primary); box-shadow: 0 0 0 3px rgba(37,99,235,0.1); }
.form-textarea { resize: vertical; min-height: 80px; }
```

### 2.12 表格 Table

```html
<div class="table-wrap">
    <table>
        <thead>
            <tr>
                <th>姓名</th><th>学校</th><th>状态</th><th>操作</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td>林小明</td><td>北京市第三中学</td>
                <td><span class="badge badge-success">正常</span></td>
                <td><button class="btn btn-sm btn-secondary">编辑</button></td>
            </tr>
        </tbody>
    </table>
</div>
```

```css
.table-wrap { overflow-x: auto; }
table { width: 100%; border-collapse: collapse; }
thead th { padding: 10px 16px; font-size: 12px; font-weight: 600; color: var(--text-muted); text-align: left; background: var(--bg); border-bottom: 1px solid var(--border); }
tbody td { padding: 12px 16px; font-size: 14px; color: var(--text-dark); border-bottom: 1px solid var(--border-light); }
tbody tr:last-child td { border-bottom: none; }
tbody tr:hover { background: var(--bg-warm); }
```

### 2.13 分页 Pagination

```html
<div class="pagination">
    <div class="pagination-info">共 256 条，每页 20 条</div>
    <div class="pagination-controls">
        <button class="page-btn" disabled>‹</button>
        <button class="page-btn active">1</button>
        <button class="page-btn">2</button>
        <button class="page-btn">3</button>
        <button class="page-btn">›</button>
    </div>
</div>
```

### 2.14 统计卡片 Stat Card

```html
<div class="stat-card">
    <div class="stat-icon blue">📚</div>
    <div class="stat-info">
        <div class="stat-label">学习时长</div>
        <div class="stat-value">12.5h</div>
        <div class="stat-trend up">↑ 8.3% vs 上期</div>
    </div>
</div>
```

```css
.stat-card { background: var(--bg-white); border-radius: var(--radius-lg); border: 1px solid var(--border); padding: 20px; display: flex; align-items: flex-start; gap: 16px; }
.stat-icon { width: 44px; height: 44px; border-radius: var(--radius); display: flex; align-items: center; justify-content: center; font-size: 22px; }
.stat-icon.blue { background: var(--primary-bg); }
.stat-icon.green { background: var(--success-bg); }
.stat-icon.orange { background: var(--warning-bg); }
.stat-icon.red { background: var(--error-bg); }
.stat-value { font-size: 26px; font-weight: 700; color: var(--text-dark); }
.stat-trend.up { color: var(--success); }
.stat-trend.down { color: var(--error); }
```

---

## 三、业务组件

### 3.1 用户学习卡片（学生首页）

```html
<div class="learn-card">
    <div class="learn-card-header">
        <div class="learn-avatar">林</div>
        <div class="learn-info">
            <div class="learn-name">林小明</div>
            <div class="learn-meta">初三(1)班 · VIP会员</div>
        </div>
        <div class="learn-level">Lv.12</div>
    </div>
    <div class="learn-stats">
        <div class="learn-stat">
            <div class="learn-stat-value">3,580</div>
            <div class="learn-stat-label">经验值</div>
        </div>
        <div class="learn-stat">
            <div class="learn-stat-value">78%</div>
            <div class="learn-stat-label">正确率</div>
        </div>
        <div class="learn-stat">
            <div class="learn-stat-value">7天</div>
            <div class="learn-stat-label">连续学习</div>
        </div>
    </div>
    <div class="learn-progress">
        <div class="learn-progress-bar">
            <div class="learn-progress-fill" style="width: 65%;"></div>
        </div>
        <span class="learn-progress-label">今日目标 65%</span>
    </div>
</div>
```

### 3.2 课程卡片

```html
<div class="course-card">
    <div class="course-card-thumb" style="background: linear-gradient(...)">
        <span class="course-thumb-emoji">📐</span>
    </div>
    <div class="course-card-body">
        <div class="course-name">二次函数专项突破</div>
        <div class="course-teacher">张明远老师</div>
        <div class="course-meta">
            <span class="course-rating">⭐ 4.9</span>
            <span class="course-students">12,456人学习</span>
        </div>
        <div class="course-footer">
            <div class="course-price">¥299</div>
            <button class="btn btn-primary btn-sm">立即购买</button>
        </div>
    </div>
</div>
```

### 3.3 成就卡片

```html
<div class="achievement-card">
    <div class="achievement-icon">🏆</div>
    <div class="achievement-name">七连胜</div>
    <div class="achievement-desc">连续学习7天</div>
    <div class="achievement-progress">
        <div class="achievement-progress-fill gold" style="width: 100%;"></div>
    </div>
    <div class="achievement-progress-text">已解锁</div>
</div>
```

### 3.4 宠物卡片

```html
<div class="pet-card">
    <div class="pet-card-header">
        <div class="pet-emoji">🐹</div>
        <div class="pet-info">
            <div class="pet-name">学渣鼠</div>
            <div class="pet-level">Lv.15</div>
        </div>
        <div class="pet-status-badge active">🟢 活力充沛</div>
    </div>
    <div class="pet-stats">
        <div class="pet-stat">
            <div class="pet-stat-label">体力</div>
            <div class="pet-stat-bar"><div class="pet-stat-fill green" style="width: 80%;"></div></div>
        </div>
    </div>
</div>
```

### 3.5 题目卡片

```html
<div class="question-card">
    <div class="question-tag math">数学</div>
    <div class="question-type">选择题</div>
    <div class="question-content">已知二次函数 y = ax² + bx + c (a≠0)，下列说法正确的是？</div>
    <div class="question-options">
        <div class="question-option">A. 图像一定经过原点</div>
        <div class="question-option">B. 图像一定关于y轴对称</div>
        <div class="question-option correct">C. 顶点坐标为 (-b/2a, (4ac-b²)/4a)</div>
        <div class="question-option">D. a>0时，函数值恒为正</div>
    </div>
    <div class="question-footer">
        <span class="question-difficulty">难度：困难</span>
        <span class="question-action-btn practice" onclick="showModal()">去练习 →</span>
    </div>
</div>
```

---

## 四、后台管理组件

### 4.1 后台侧边栏布局

> 详见 `ui/admin/_template.html`

### 4.2 筛选栏 Filter Bar

```html
<div class="filter-bar">
    <div class="filter-item">
        <span class="filter-label">角色</span>
        <select class="filter-select">
            <option>全部</option><option>学生</option><option>家长</option><option>教师</option>
        </select>
    </div>
    <div class="filter-item">
        <span class="filter-label">状态</span>
        <select class="filter-select">
            <option>全部</option><option>正常</option><option>禁用</option>
        </select>
    </div>
    <div class="filter-search">
        <span>🔍</span>
        <input type="text" placeholder="搜索姓名、手机号...">
    </div>
    <button class="btn btn-primary btn-sm">筛选</button>
    <button class="btn btn-secondary btn-sm">重置</button>
</div>
```

---

*本文档由 枢机 编写，版本 v1.0*
*伴学网 UI 组件库规范*
