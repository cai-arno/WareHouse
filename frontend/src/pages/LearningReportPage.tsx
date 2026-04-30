import { useState } from 'react'
import { Layout, Card, Typography, Button, Progress, Tabs } from 'antd'
import { useNavigate } from 'react-router-dom'
import { ArrowLeftOutlined, DownloadOutlined, ShareAltOutlined, FileTextOutlined } from '@ant-design/icons'
import { useAuthStore } from '../stores/authStore'

const { Header, Content } = Layout
const { Title, Text, Paragraph } = Typography

const weekDays = ['周一', '周二', '周三', '周四', '周五', '周六', '周日']
const weekData = [60, 80, 45, 95, 70, 55, 88]

const subjectData = [
  { name: '数学', icon: '📐', color: '#3B82F6', score: 85, width: 85, trend: 'up', change: 3 },
  { name: '物理', icon: '⚡', color: '#F59E0B', score: 88, width: 82, trend: 'up', change: 5 },
  { name: '化学', icon: '🧪', color: '#10B981', score: 82, width: 78, trend: 'down', change: 2 },
  { name: '语文', icon: '📝', color: '#EF4444', score: 76, width: 68, trend: 'down', change: 1 },
  { name: '英语', icon: '🔤', color: '#8B5CF6', score: 78, width: 72, trend: 'up', change: 4 },
]

const knowledgePoints = [
  { name: '一元二次方程', status: 'master', rate: 95 },
  { name: '三角函数', status: 'learning', rate: 68 },
  { name: '平面向量', status: 'weak', rate: 45 },
  { name: '化学方程式', status: 'learning', rate: 72 },
]

const suggestions = [
  { icon: '📐', bg: '#EFF6FF', title: '加强二次函数练习', desc: '本周在二次函数图像变换题型上正确率偏低，建议每天完成10道相关练习，坚持一周。' },
  { icon: '🧪', bg: '#DCFCE7', title: '巩固化学基础概念', desc: '氧化还原反应是化学难点，建议先复习化合价口诀，再做配平练习。' },
  { icon: '📝', bg: '#FEF3C7', title: '提升语文阅读能力', desc: '文言文阅读失分较多，建议每天朗读一篇古文，积累实词虚词用法。' },
]

const timeline = [
  { icon: '▶', bg: '#8B5CF6', title: '完成二次函数专项练习', desc: '正确率 80%，用时 25分钟，获得 50 经验值', time: '今天 14:30' },
  { icon: '📝', bg: '#2563EB', title: '完成化学第一章测试', desc: '得分 85，击败 78% 的同学', time: '昨天 16:45' },
  { icon: '⭐', bg: '#F59E0B', title: '宠物「学渣鼠」升级到 Lv.15', desc: '解锁新技能「学业加成」', time: '昨天 15:20' },
  { icon: '✓', bg: '#10B981', title: '完成连续学习打卡 7 天', desc: '获得成就「七连胜」', time: '昨天 12:00' },
  { icon: '▶', bg: '#8B5CF6', title: '观看「物理力学基础」课程', desc: '学习时长 45分钟，完成课后练习', time: '4月25日 10:15' },
]

export default function LearningReportPage() {
  const [period, setPeriod] = useState('month')
  const { user: _user } = useAuthStore()
  const navigate = useNavigate()

  const tabItems = [
    {
      key: 'overview',
      label: '学习概览',
      children: (
        <div style={{ padding: '1rem 0' }}>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: 16, marginBottom: 24 }}>
            {[
              { icon: '📚', bg: '#EFF6FF', value: '12.5h', label: '学习时长', trend: 'up', trendText: '↑ 8.3% vs 上期' },
              { icon: '✅', bg: '#DCFCE7', value: '156', label: '完成题目', trend: 'up', trendText: '↑ 23 vs 上期' },
              { icon: '🎯', bg: '#FEF3C7', value: '78%', label: '平均正确率', trend: 'down', trendText: '↓ 2.1% vs 上期' },
              { icon: '🔥', bg: '#FEE2E2', value: '7天', label: '连续学习', trend: 'up', trendText: '🏆 打破记录！' },
            ].map((item, i) => (
              <Card key={i} style={{ borderRadius: 12 }} styles={{ body: { padding: 20 } }}>
                <div style={{ display: 'flex', alignItems: 'flex-start', gap: 16 }}>
                  <div style={{ width: 48, height: 48, borderRadius: 8, background: item.bg, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 24 }}>
                    {item.icon}
                  </div>
                  <div>
                    <Text type="secondary" style={{ fontSize: 13 }}>{item.label}</Text>
                    <div style={{ fontSize: 28, fontWeight: 700, color: 'rgba(0,0,0,0.95)', lineHeight: 1.2 }}>{item.value}</div>
                    <Text style={{ fontSize: 12, color: item.trend === 'up' ? '#10B981' : '#EF4444' }}>{item.trendText}</Text>
                  </div>
                </div>
              </Card>
            ))}
          </div>

          <div style={{ display: 'grid', gridTemplateColumns: '2fr 1fr', gap: 20, marginBottom: 24 }}>
            <Card style={{ borderRadius: 16 }} styles={{ body: { padding: 20 } }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 16 }}>
                <Text strong style={{ fontSize: 15 }}>📈 学习趋势</Text>
                <select style={{ padding: '4px 8px', border: '1px solid rgba(0,0,0,0.1)', borderRadius: 4, fontSize: 12 }}>
                  <option>按学习时长</option>
                  <option>按做题数</option>
                  <option>按正确率</option>
                </select>
              </div>
              <div style={{ display: 'flex', alignItems: 'flex-end', gap: 12, height: 180, padding: '0 8px' }}>
                {weekData.map((h, i) => (
                  <div key={i} style={{ flex: 1, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 8, height: '100%' }}>
                    <div style={{ flex: 1, width: '100%', display: 'flex', alignItems: 'flex-end' }}>
                      <div style={{ width: '100%', height: `${h}%`, background: 'linear-gradient(to top, #2563EB, #60A5FA)', borderRadius: '4px 4px 0 0' }} />
                    </div>
                    <span style={{ fontSize: 11, color: '#64748B' }}>{weekDays[i]}</span>
                  </div>
                ))}
              </div>
            </Card>

            <Card style={{ borderRadius: 16 }} styles={{ body: { padding: 20 } }}>
              <Text strong style={{ fontSize: 15, display: 'block', marginBottom: 16 }}>🧠 能力雷达</Text>
              <div style={{ display: 'flex', justifyContent: 'center', marginBottom: 16 }}>
                <div style={{ width: 180, height: 180, position: 'relative' }}>
                  {[40, 80, 120, 160].map((size, i) => (
                    <div key={i} style={{ position: 'absolute', top: '50%', left: '50%', transform: 'translate(-50%, -50%)', width: size, height: size, border: '2px dashed rgba(0,0,0,0.1)', borderRadius: '50%' }} />
                  ))}
                  <div style={{ position: 'absolute', top: '50%', left: '50%', transform: 'translate(-50%, -50%)', width: 140, height: 100, background: 'rgba(37,99,235,0.2)', clipPath: 'polygon(50% 0%, 100% 40%, 80% 100%, 20% 100%, 0% 40%)' }} />
                </div>
              </div>
              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 8 }}>
                {[
                  { color: '#2563EB', text: '记忆力 85%' },
                  { color: '#10B981', text: '专注度 92%' },
                  { color: '#F59E0B', text: '逻辑力 78%' },
                  { color: '#8B5CF6', text: '计算力 82%' },
                ].map((item, i) => (
                  <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 8, fontSize: 12 }}>
                    <div style={{ width: 10, height: 10, borderRadius: '50%', background: item.color }} />
                    <span>{item.text}</span>
                  </div>
                ))}
              </div>
            </Card>
          </div>

          <Card style={{ borderRadius: 16, marginBottom: 24 }} styles={{ body: { padding: 20 } }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 16 }}>
              <Text strong style={{ fontSize: 15 }}>📚 各科目表现</Text>
              <a style={{ fontSize: 13, color: '#2563EB' }}>查看详情 →</a>
            </div>
            <div style={{ display: 'flex', flexDirection: 'column', gap: 16 }}>
              {subjectData.map((s, i) => (
                <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 16 }}>
                  <div style={{ width: 40, height: 40, borderRadius: 8, background: `${s.color}20`, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 20 }}>{s.icon}</div>
                  <div style={{ flex: 1 }}>
                    <Text style={{ fontSize: 14, fontWeight: 600, marginBottom: 6 }}>{s.name}</Text>
                    <Progress percent={s.width} showInfo={false} strokeColor={s.color} trailColor="#E2E8F0" />
                  </div>
                  <div style={{ width: 70, textAlign: 'right' }}>
                    <div style={{ fontSize: 18, fontWeight: 700 }}>{s.score}</div>
                    <Text type="secondary" style={{ fontSize: 11 }}>分</Text>
                  </div>
                  <div style={{ width: 70, textAlign: 'right', color: s.trend === 'up' ? '#10B981' : '#EF4444', fontSize: 12 }}>
                    {s.trend === 'up' ? '↑' : '↓'} {s.change}
                  </div>
                </div>
              ))}
            </div>
          </Card>

          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1.5fr', gap: 20 }}>
            <Card style={{ borderRadius: 16 }} styles={{ body: { padding: 20 } }}>
              <Text strong style={{ fontSize: 15, display: 'block', marginBottom: 16 }}>⚠️ 薄弱知识点</Text>
              <div style={{ background: '#FEE2E2', border: '1px solid #EF4444', borderRadius: 12, padding: 16, marginBottom: 16 }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: 8, marginBottom: 12 }}>
                  <span>🔴</span>
                  <Text strong style={{ color: '#EF4444', fontSize: 14 }}>需要加强</Text>
                </div>
                {['二次函数图像变换', '氧化还原反应配平', '文言文阅读理解'].map((item, i) => (
                  <div key={i} style={{ display: 'flex', justifyContent: 'space-between', padding: '10px 12px', background: 'white', borderRadius: 8, marginBottom: 8 }}>
                    <span style={{ fontSize: 13 }}>{item}</span>
                    <a style={{ fontSize: 12, color: '#2563EB' }}>去练习 →</a>
                  </div>
                ))}
              </div>
              <Text strong style={{ fontSize: 13, display: 'block', marginBottom: 12 }}>📊 知识点掌握</Text>
              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12 }}>
                {knowledgePoints.map((kp, i) => (
                  <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 10, padding: 12, background: '#F8FAFC', borderRadius: 8 }}>
                    <div style={{ width: 32, height: 32, borderRadius: 4, background: kp.status === 'master' ? '#DCFCE7' : kp.status === 'weak' ? '#FEE2E2' : '#FEF3C7', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 16 }}>
                      {kp.status === 'master' ? '✓' : kp.status === 'weak' ? '!' : '📖'}
                    </div>
                    <div>
                      <div style={{ fontSize: 13, fontWeight: 600 }}>{kp.name}</div>
                      <div style={{ fontSize: 11, color: '#64748B' }}>掌握度 {kp.rate}%</div>
                    </div>
                    <div style={{ fontSize: 14, fontWeight: 700, color: kp.rate >= 80 ? '#10B981' : kp.rate >= 60 ? '#F59E0B' : '#EF4444' }}>
                      {kp.rate}%
                    </div>
                  </div>
                ))}
              </div>
            </Card>

            <Card style={{ borderRadius: 16 }} styles={{ body: { padding: 20 } }}>
              <Text strong style={{ fontSize: 15, display: 'block', marginBottom: 16 }}>💡 学习建议</Text>
              <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
                {suggestions.map((s, i) => (
                  <div key={i} style={{ display: 'flex', alignItems: 'flex-start', gap: 12, padding: 14, background: '#F8FAFC', borderRadius: 8 }}>
                    <div style={{ width: 36, height: 36, borderRadius: 8, background: s.bg, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 18, flexShrink: 0 }}>{s.icon}</div>
                    <div style={{ flex: 1 }}>
                      <div style={{ fontSize: 14, fontWeight: 600, marginBottom: 4 }}>{s.title}</div>
                      <Paragraph type="secondary" style={{ fontSize: 13, margin: 0 }}>{s.desc}</Paragraph>
                    </div>
                    <Button size="small" type="primary" style={{ background: '#2563EB', borderRadius: 4 }}>去学习</Button>
                  </div>
                ))}
              </div>
            </Card>
          </div>
        </div>
      ),
    },
    {
      key: 'activity',
      label: '学习足迹',
      children: (
        <div style={{ padding: '1rem 0' }}>
          <Card style={{ borderRadius: 16 }} styles={{ body: { padding: 20 } }}>
            <div style={{ display: 'flex', flexDirection: 'column' }}>
              {timeline.map((item, i) => (
                <div key={i} style={{ display: 'flex', gap: 12, padding: '12px 0', position: 'relative' }}>
                  {i < timeline.length - 1 && <div style={{ position: 'absolute', left: 11, top: 36, bottom: -12, width: 2, background: 'rgba(0,0,0,0.1)' }} />}
                  <div style={{ width: 24, height: 24, borderRadius: '50%', background: item.bg, color: 'white', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 12, flexShrink: 0, zIndex: 1 }}>
                    {item.icon}
                  </div>
                  <div>
                    <div style={{ fontSize: 14, fontWeight: 600, marginBottom: 2 }}>{item.title}</div>
                    <div style={{ fontSize: 12, color: '#64748B', marginBottom: 4 }}>{item.desc}</div>
                    <div style={{ fontSize: 11, color: '#94A3B8' }}>{item.time}</div>
                  </div>
                </div>
              ))}
            </div>
          </Card>
        </div>
      ),
    },
  ]

  return (
    <Layout style={{ minHeight: '100vh', background: '#f0f2f5' }}>
      <Header style={{ background: 'white', display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: '0 1.5rem', boxShadow: '0 2px 8px rgba(0,0,0,0.06)', position: 'sticky', top: 0, zIndex: 100 }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
          <Button type="text" icon={<ArrowLeftOutlined />} onClick={() => navigate('/parent')} style={{ color: '#64748B' }}>
            返回
          </Button>
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
            <span style={{ fontSize: '1.5rem' }}>📊</span>
            <Title level={4} style={{ margin: 0, color: '#2563EB' }}>学习报告</Title>
          </div>
        </div>
        <div style={{ display: 'flex', gap: 8 }}>
          <Button icon={<DownloadOutlined />} style={{ borderRadius: 8 }}>导出PDF</Button>
          <Button type="primary" icon={<ShareAltOutlined />} style={{ background: '#2563EB', borderRadius: 8 }}>分享报告</Button>
        </div>
      </Header>

      <Content style={{ maxWidth: 1200, margin: '0 auto', padding: '1.5rem 1rem' }}>
        <Card style={{ borderRadius: 16, marginBottom: 24 }} styles={{ body: { padding: '0 20px 20px' } }}>
          <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginBottom: 24, flexWrap: 'wrap', gap: 16 }}>
            <div>
              <Title level={4} style={{ margin: '16px 0 4px' }}>📊 学习报告</Title>
              <Text type="secondary">林小明 · 初三(1)班 · 报告周期：2026年4月21日 - 4月27日</Text>
            </div>
            <div style={{ display: 'flex', gap: 8, background: 'white', border: '1px solid rgba(0,0,0,0.1)', borderRadius: 8, padding: 4 }}>
              {['本周', '本月', '本学期', '自定义'].map((p) => (
                <Button
                  key={p}
                  type={period === p ? 'primary' : 'text'}
                  onClick={() => setPeriod(p)}
                  style={{ borderRadius: 4, background: period === p ? '#2563EB' : 'transparent' }}
                >
                  {p}
                </Button>
              ))}
            </div>
          </div>
          <Tabs items={tabItems} />
        </Card>
      </Content>
    </Layout>
  )
}