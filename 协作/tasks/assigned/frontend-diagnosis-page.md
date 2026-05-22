# 任务：前端能力诊断页面

> 创建时间：2026-05-15 23:08:03 | 优先级：P2 | 状态：✅ 已完成
> 执行：天衡（subagent） | 完成时间：2026-05-15 23:47

## 任务描述

基于后端已完成的6个能力诊断API，开发前端页面。

## 验收标准

1. 页面能调用并展示 `/ability/diagnosis` 数据
2. 雷达图(`/ability/radar`)能正常渲染6个维度
3. 弱项分析(`/ability/weak-points`)正确显示
4. 推荐练习(`/ability/recommend-exercises`)能展示
5. 历史记录(`/ability/history`)能分页展示
6. 重新诊断按钮(`/ability/rediagnosis`)能触发并刷新数据

## API端点(后端端口8888)

- `GET /api/v1/ability/diagnosis` - 获取当前诊断
- `GET /api/v1/ability/radar` - 雷达图数据
- `GET /api/v1/ability/weak-points` - 弱项
- `GET /api/v1/ability/recommend-exercises` - 推荐练习
- `GET /api/v1/ability/history` - 历史记录
- `POST /api/v1/ability/rediagnosis` - 重新诊断

## 技术要求

- React + TypeScript + Ant Design
- 使用 @ant-design/charts 或 recharts 绘制雷达图
- 路由：`/diagnosis`
- 用户认证token从localStorage获取，axios拦截器处理401

## 负责人

绘颜（前端UI专家）

## 交付物

- `frontend/src/pages/DiagnosisPage.tsx`
- 或在 `PracticePage.tsx` 中新增Tab

## 状态记录

| 2026-05-15 23:08 | 任务创建 | 🔲 待开始 |
| 2026-05-15 23:47 | 天衡（subagent）实现 | ✅ 完成 |