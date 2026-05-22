import { useState } from 'react'
import { Layout, Card, Typography, Button, Progress, Badge, Tabs, List, Avatar } from 'antd'
import { useNavigate } from 'react-router-dom'
import { BellOutlined, BellFilled, FileTextOutlined, ArrowLeftOutlined } from '@ant-design/icons'
import { useAuthStore } from '../stores/authStore'

const { Header, Content } = Layout
const { Title, Text, Paragraph } = Typography

const mockNotifications = [
  { id: 1, type: 'warning', title: '期中考试成绩待确认', desc: '请在4月28日前确认林小明的期中考试成绩', time: '2小时前', read: false },
  { id: 2, type: 'info', title: '数学薄弱点提醒', desc: '林小明在二次函数图像变换题型上正确率偏低', time: '昨天', read: false },
  { id: 3, type: 'success', title: '学习目标达成', desc: '林小明已连续学习7天，打破个人记录！', time: '昨天', read: true },
  { id: 4, type: 'info', title: '家长会通知', desc: '5月5日将举行期中家长会，请提前安排时间', time: '3天前', read: true },
]

const subjectData = [
  { name: '数学', icon: '📐', color: 'var(--color-info)', score: 85, width: 75 },
  { name: '物理', icon: '⚡', color: 'var(--color-warning)', score: 88, width: 82 },
  { name: '化学', icon: '🧪', color: 'var(--color-success)', score: 82, width: 78 },
  { name: '语文', icon: '📝', color: 'var(--color-danger)', score: 76, width: 68 },
  { name: '英语', icon: '🔤', color: '#8B5CF6', score: 78, width: 72 },
]

const _recentActivities = [
  { icon: '✓', bg: '#DCFCE7', text: <>完成了 <strong>二次函数专项练习</strong>，正确率 80%</>, time: '今天 14:30' },
  { icon: '📖', bg: '#EFF6FF', text: <>开始学习 <strong>物理力学基础</strong></>, time: '今天 10:15' },
  { icon: '📝', bg: '#FEF3C7', text: <>完成 <strong>化学第一章测试</strong>，得分 85</>, time: '昨天 16:45' },
  { icon: '⭐', bg: '#FEE2E2', text: <>宠物 <strong>学渣鼠</strong> 升级到 Lv.15</>, time: '昨天 15:20' },
]

const weekDays = ['周一', '周二', '周三', '周四', '周五', '周六', '周日']
const weekData = [60, 80, 45, 90, 70, 55, 85]

export default function ParentHomePage() {
  const [notifications] = useState(mockNotifications)
  const { user: _user } = useAuthStore()
  const navigate = useNavigate()
  const unreadCount = notifications.filter((n) => !n.read).length

  const handleBack = () => {
    navigate('/home')
  }

  const tabItems = [
    {
      key: 'overview',
      label: <span><FileTextOutlined /> 学习概览</span>,
      children: (
        <div style={{ padding: '1rem 0' }}>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(180px, 1fr))', gap: 16, marginBottom: 24 }}>
            {[
              { icon: '📚', bg: '#EFF6FF', value: '86', label: '本周做题', trend: 'up', trendText: '↑ 12% vs 上周' },
              { icon: '⏰', bg: '#DCFCE7', value: '12.5h', label: '学习时长', trend: 'up', trendText: '↑ 8% vs 上周' },
              { icon: '🎯', bg: '#FEF3C7', value: '78%', label: '正确率', trend: 'down', trendText: '↓ 3% vs 上周' },
              { icon: '🔥', bg: '#FEE2E2', value: '7天', label: '连续学习', trend: 'up', trendText: '打破记录！' },
            ].map((item, i) => (
              <Card key={i} style={{ borderRadius: 'var(--radius-md)' }} styles={{ body: { padding: 20 } }}>
                <div style={{ display: 'flex', alignItems: 'flex-start', gap: 16 }}>
                  <div style={{ width: 48, height: 48, borderRadius: 'var(--radius-sm)', background: item.bg, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 24 }}>
                    {item.icon}
                  </div>
                  <div>
                    <Text type="secondary" style={{ fontSize: 14 }}>{item.label}</Text>
                    <div style={{ fontSize: 28, fontWeight: 700, color: 'rgba(0,0,0,0.95)', lineHeight: 1.2 }}>{item.value}</div>
                    <Text style={{ fontSize: 12, color: item.trend === 'up' ? 'var(--color-success)' : 'var(--color-danger)' }}>{item.trendText}</Text>
                  </div>
                </div>
              </Card>
            ))}
          </div>

          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(350px, 1fr))', gap: 24 }}>
            <Card style={{ borderRadius: 'var(--radius-lg)' }} styles={{ body: { padding: 20 } }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 16 }}>
                <Text strong style={{ fontSize: 16 }}>📈 本周学习趋势</Text>
                <span style={{ fontSize: 13, color: 'var(--color-info)', cursor: 'pointer' }} onClick={() => navigate('/parent/report')}>查看详情 →</span>
              </div>
              <div style={{ display: 'flex', alignItems: 'flex-end', gap: 8, height: 160, padding: '0 8px' }}>
                {weekData.map((h, i) => (
                  <div key={i} style={{ flex: 1, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 8, height: '100%' }}>
                    <div style={{ flex: 1, width: '100%', display: 'flex', alignItems: 'flex-end' }}>
                      <div style={{ width: '100%', height: `${h}%`, background: 'linear-gradient(to top, var(--color-info), #60A5FA)', borderRadius: '4px 4px 0 0' }} />
                    </div>
                    <span style={{ fontSize: 11, color: '#475569' }}>{weekDays[i]}</span>
                  </div>
                ))}
              </div>
              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 16, marginTop: 16 }}>
                <div style={{ background: '#F8FAFC', borderRadius: 'var(--radius-sm)', padding: 16, textAlign: 'center' }}>
                  <div style={{ fontSize: 24, fontWeight: 700, color: 'var(--color-info)' }}>78%</div>
                  <Text type="secondary" style={{ fontSize: 13 }}>本周正确率</Text>
                </div>
                <div style={{ background: '#F8FAFC', borderRadius: 'var(--radius-sm)', padding: 16, textAlign: 'center' }}>
                  <div style={{ fontSize: 24, fontWeight: 700, color: 'var(--color-info)' }}>86</div>
                  <Text type="secondary" style={{ fontSize: 13 }}>完成题目数</Text>
                </div>
              </div>
            </Card>

            <Card style={{ borderRadius: 'var(--radius-lg)' }} styles={{ body: { padding: 20 } }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 16 }}>
                <Text strong style={{ fontSize: 16 }}>⏰ 待办提醒</Text>
                <Badge count={3} style={{ background: 'var(--color-danger)' }} />
              </div>
              <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
                {[
                  { text: '期中考试成绩确认', deadline: '截止：4月28日', urgent: true },
                  { text: '数学薄弱点复习', deadline: '建议本周完成', urgent: false },
                  { text: '安排家长会时间', deadline: '5月5日', urgent: false },
                ].map((todo, i) => (
                  <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 12, padding: 12, background: '#F8FAFC', borderRadius: 'var(--radius-sm)' }}>
                    <div style={{ width: 20, height: 20, border: '2px solid rgba(0,0,0,0.1)', borderRadius: 4 }} />
                    <div style={{ flex: 1 }}>
                      <div style={{ fontSize: 14, color: 'rgba(0,0,0,0.95)' }}>{todo.text}</div>
                      <div style={{ fontSize: 12, color: '#475569' }}>{todo.deadline}</div>
                    </div>
                    <span style={{ fontSize: 11, fontWeight: 600, padding: '2px 8px', borderRadius: 4, background: todo.urgent ? '#FEE2E2' : '#F6F5F4', color: todo.urgent ? 'var(--color-danger)' : '#475569' }}>
                      {todo.urgent ? '紧急' : '常规'}
                    </span>
                  </div>
                ))}
              </div>
              <div style={{ marginTop: 20 }}>
                <Text strong style={{ fontSize: 14, display: 'block', marginBottom: 12 }}>快捷操作</Text>
                <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12 }}>
                  {[
                    { icon: '📞', text: '联系老师' },
                    { icon: '💰', text: '购买课程' },
                    { icon: '📊', text: '查看报告' },
                    { icon: '⚙️', text: '学习设置' },
                  ].map((action, i) => (
                    <Button key={i} style={{ display: 'flex', alignItems: 'center', gap: 10, padding: '14px 12px', borderRadius: 'var(--radius-sm)', height: 'auto' }}>
                      <span style={{ width: 36, height: 36, borderRadius: 'var(--radius-sm)', background: 'white', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 18 }}>{action.icon}</span>
                      <span style={{ fontSize: 14, fontWeight: 500 }}>{action.text}</span>
                    </Button>
                  ))}
                </div>
              </div>
            </Card>
          </div>
        </div>
      ),
    },
    {
      key: 'notifications',
      label: <span><BellOutlined /> 通知 {unreadCount > 0 && <Badge count={unreadCount} style={{ marginLeft: 4 }} />}</span>,
      children: (
        <div style={{ padding: '1rem 0' }}>
          <List
            dataSource={notifications}
            renderItem={(item) => (
              <List.Item
                style={{ padding: '16px 20px', background: item.read ? 'white' : '#EFF6FF', borderRadius: 'var(--radius-md)', marginBottom: 8, cursor: 'pointer' }}
              >
                <List.Item.Meta
                  avatar={
                    <Avatar style={{ background: item.type === 'warning' ? '#FEF3C7' : item.type === 'success' ? '#DCFCE7' : '#EFF6FF', fontSize: 20 }}>
                      {item.type === 'warning' ? '⚠️' : item.type === 'success' ? '✓' : '📋'}
                    </Avatar>
                  }
                  title={<Text strong={!item.read}>{item.title}</Text>}
                  description={
                    <>
                      <Paragraph style={{ margin: '4px 0 0', color: '#475569', fontSize: 13 }}>{item.desc}</Paragraph>
                      <Text type="secondary" style={{ fontSize: 12 }}>{item.time}</Text>
                    </>
                  }
                />
              </List.Item>
            )}
          />
        </div>
      ),
    },
  ]

  return (
    <Layout style={{ minHeight: '100vh', background: '#f0f2f5' }}>
      <Header style={{ background: 'white', display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: '0 1.5rem', boxShadow: '0 2px 8px rgba(0,0,0,0.06)', position: 'sticky', top: 0, zIndex: 100 }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
          <Button type="text" icon={<ArrowLeftOutlined />} onClick={handleBack} style={{ color: '#475569' }} />
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
            <span style={{ fontSize: '1.5rem' }}>📚</span>
            <Title level={4} style={{ margin: 0, color: 'var(--color-info)' }}>伴学网</Title>
          </div>
        </div>
        <div style={{ display: 'flex', alignItems: 'center', gap: 16 }}>
          <Button type="text" icon={<BellFilled />} onClick={() => {}} style={{ fontSize: 20 }} />
          <Avatar style={{ background: 'linear-gradient(135deg, var(--color-info), #8B5CF6)' }}>王</Avatar>
        </div>
      </Header>

      <Content style={{ maxWidth: 1200, margin: '0 auto', padding: '1.5rem 1rem' }}>
        <Card
          style={{ borderRadius: 'var(--radius-lg)', marginBottom: 24, background: 'linear-gradient(135deg, var(--color-info) 0%, #1D4ED8 100%)', border: 'none' }}
          styles={{ body: { padding: 32 } }}
        >
          <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', flexWrap: 'wrap', gap: 24 }}>
            <div>
              <Title level={4} style={{ color: 'white', margin: '0 0 8px 0' }}>王先生/女士，晚上好！👋</Title>
              <Text style={{ color: 'rgba(255,255,255,0.9)', fontSize: 15 }}>这里是您孩子的学习情况汇总，请查收。</Text>
            </div>
            <div style={{ background: 'rgba(255,255,255,0.15)', borderRadius: 'var(--radius-md)', padding: '20px 24px', display: 'flex', alignItems: 'center', gap: 16 }}>
              <div style={{ width: 56, height: 56, borderRadius: '50%', background: 'white', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 28 }}>🧑‍🎓</div>
              <div>
                <Text strong style={{ color: 'white', fontSize: 18 }}>林小明</Text>
                <Text style={{ color: 'rgba(255,255,255,0.9)', fontSize: 14, display: 'block' }}>初三(1)班 · 第23名/45人</Text>
              </div>
            </div>
          </div>
        </Card>

        <Card style={{ borderRadius: 'var(--radius-lg)', marginBottom: 24 }} styles={{ body: { padding: 20 } }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 16 }}>
            <Text strong style={{ fontSize: 16 }}>📚 各科目表现</Text>
            <span style={{ fontSize: 13, color: 'var(--color-info)', cursor: 'pointer' }} onClick={() => navigate('/parent/report')}>查看详情 →</span>
          </div>
          <div style={{ display: 'flex', flexDirection: 'column', gap: 16 }}>
            {subjectData.map((s, i) => (
              <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 16 }}>
                <div style={{ width: 44, height: 44, borderRadius: 'var(--radius-sm)', background: `${s.color}20`, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 22 }}>{s.icon}</div>
                <div style={{ flex: 1 }}>
                  <Text style={{ fontSize: 15, fontWeight: 600, marginBottom: 4, display: 'block' }}>{s.name}</Text>
                  <Progress percent={s.width} showInfo={false} strokeColor={s.color} trailColor="#E2E8F0" />
                </div>
                <div style={{ width: 60, textAlign: 'right' }}>
                  <div style={{ fontSize: 18, fontWeight: 700 }}>{s.score}</div>
                  <Text type="secondary" style={{ fontSize: 12 }}>分</Text>
                </div>
              </div>
            ))}
          </div>
        </Card>

        <Card style={{ borderRadius: 'var(--radius-lg)' }} styles={{ body: { padding: 0 } }}>
          <Tabs items={tabItems} style={{ padding: '0 20px' }} />
        </Card>
      </Content>
    </Layout>
  )
}