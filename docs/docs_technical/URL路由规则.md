# 伴学网 URL 路由规则

> 本文档定义伴学网所有页面的路由规则，供前端开发使用。
> 路径前缀：`/pages/`（H5端）、`/admin/`（管理后台）
> 所有页面文件统一存放在 `ui/` 目录。

---

## 一、学生端（H5 / 微信小程序）

### 1.1 学习核心

| 页面名称 | 文件路径 | 路由 | 参数 |
|----------|----------|------|------|
| 学习首页 | `ui/student-home.html` | `/pages/index/index` | 无 |
| 题库练习 | `ui/practice.html` | `/pages/practice/practice` | `?subject=math&chapter=二次函数` |
| 课程详情 | `ui/course-detail.html` | `/pages/course/detail` | `?id=COURSE_001` |
| 学习报告 | `ui/report.html` | `/pages/report/report` | `?period=week\|month\|term` |
| 成就系统 | `ui/achievement.html` | `/pages/achievement/achievement` | 无 |
| 宠物中心 | `ui/pet-center.html` | `/pages/pet/pet` | `?pet_id=PET_001` |

### 1.2 个人中心

| 页面名称 | 文件路径 | 路由 | 参数 |
|----------|----------|------|------|
| 个人中心 | `ui/profile.html` | `/pages/profile/profile` | 无 |
| 设置页 | （内嵌 profile.html） | `/pages/profile/settings` | `?tab=notify\|privacy` |
| 等级规则 | （内嵌 achievement.html） | `/pages/profile/level-rules` | 无 |

### 1.3 家长端

| 页面名称 | 文件路径 | 路由 | 参数 |
|----------|----------|------|------|
| 家长首页 | `ui/parent-home.html` | `/pages/parent/index` | 无 |
| 子账号绑定 | （内嵌 profile.html） | `/pages/parent/bind` | 无 |
| 学习报告详情 | `ui/report.html` | `/pages/parent/report` | `?student_id=STU_001` |

---

## 二、管理后台（PC Web）

### 2.1 布局

```
/admin/  +---------------------------+---------------------------+
         |  sidebar (240px fixed)   |  main content (flex:1)  |
         |  - Logo                  |  - header (60px)         |
         |  - nav items             |  - page content          |
         +---------------------------+---------------------------+
```

### 2.2 路由

| 页面名称 | 文件路径 | 路由 | 说明 |
|----------|----------|------|------|
| 数据看板 | `ui/admin/dashboard.html` | `/admin/index` | 首页/仪表盘 |
| 用户管理 | `ui/admin/users.html` | `/admin/users` | 学生/家长/教师列表 |
| 题库管理 | `ui/admin/questions.html` | `/admin/questions` | 题目 CRUD |
| 课程管理 | `ui/admin/courses.html` | `/admin/courses` | 课程列表/上下架 |
| 订单管理 | `ui/admin/orders.html` | `/admin/orders` | 支付订单 |
| 数据分析 | `ui/admin/analytics.html` | `/admin/analytics` | 留存/转化分析 |
| 内容审核 | `ui/admin/audit.html` | `/admin/audit` | 用户举报内容 |
| 系统设置 | `ui/admin/settings.html` | `/admin/settings` |  Banner/推送配置 |

---

## 三、页面跳转映射表

```
┌─ student-home.html ──┬→ practice.html        (题库按钮)
│                     ├→ course-detail.html   (推荐课程点击)
│                     ├→ report.html          (报告入口)
│                     ├→ achievement.html     (成就入口)
│                     ├→ pet-center.html     (宠物入口)
│                     └→ profile.html         (头像/设置)

├─ parent-home.html ──┬→ report.html          (查看学习报告)
│                    └→ profile.html         (子账号设置)

├─ practice.html ────┬→ student-home.html    (返回首页)
│                    └→ report.html          (练习后查看报告)

├─ profile.html ─────┬→ student-home.html     (底部导航)
│                   ├→ pet-center.html      (底部导航)
│                   └→ practice.html        (底部导航)

├─ achievement.html ┬→ student-home.html     (返回首页)
│                   └→ profile.html         (查看等级)

├─ pet-center.html ─┬→ student-home.html     (返回首页)
│                   └→ profile.html         (底部导航)

├─ course-detail.html├→ student-home.html    (返回首页)
│                   └→ practice.html        (去练习)

└─ report.html ─────┬→ course-detail.html   (薄弱点跳转)
                    ├→ practice.html        (去练习)
                    └→ student-home.html    (返回首页)

┌─ admin/dashboard.html ┬→ admin/users.html    (侧边栏)
│                      ├→ admin/questions.html(侧边栏)
│                      ├→ admin/courses.html  (侧边栏)
│                      └→ admin/orders.html   (侧边栏)

├─ admin/users.html ────├→ admin/questions.html(侧边栏)
├─ admin/questions.html├→ admin/users.html     (侧边栏)
└─ admin/*.html ───────└→ admin/settings.html (侧边栏)
```

---

## 四、导航栏规范

### 学生端底部 TabBar（4个标签）

| 图标 | 名称 | 路由 |
|------|------|------|
| 🏠 | 学习首页 | `student-home.html` |
| 📝 | 题库 | `practice.html` |
| 🐹 | 宠物 | `pet-center.html` |
| 👤 | 我的 | `profile.html` |

### 管理端侧边栏分组

| 分组 | 菜单项 |
|------|--------|
| 数据 | 数据看板 |
| 用户 | 用户管理 |
| 内容 | 题库管理、课程管理、内容审核 |
| 交易 | 订单管理 |
| 系统 | 系统设置 |

---

## 五、URL 参数约定

### 5.1 分页参数
```
?page=1&page_size=20
```

### 5.2 筛选参数
```
?subject=math&difficulty=hard&status=published
```

### 5.3 时间范围
```
?start_date=2026-04-01&end_date=2026-04-30
```

### 5.4 用户身份
```
?role=student|parent|teacher|admin
```

---

## 六、HTTP 状态约定（API 层参考）

| 状态码 | 含义 |
|--------|------|
| 200 | 成功 |
| 401 | 未登录 |
| 403 | 无权限 |
| 404 | 资源不存在 |
| 500 | 服务器错误 |

---

*本文档由 枢机 编写，版本 v1.0，日期 2026-04-27*
