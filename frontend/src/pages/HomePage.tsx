import { useEffect, useState } from 'react'
import { Layout, Card, Progress, Typography, Badge, Spin, message, Tabs, Grid, Button, Space } from 'antd'
import {
  LogoutOutlined,
  TrophyOutlined,
  UserOutlined,
  HomeOutlined,
  EditOutlined,
  StarOutlined,
  BookOutlined,
} from '@ant-design/icons'
import { useNavigate } from 'react-router-dom'
import { useAuthStore } from '../stores/authStore'
import { getChapters } from '../api/auth'

const { Header, Content } = Layout
const { Title, Text } = Typography
const { useBreakpoint } = Grid

interface ChapterItem {
  id: string
  name: string
  subject?: string
  grade?: string
  exam_weight?: number
}

interface ChaptersResponse {
  total: number
  chapters: ChapterItem[]
}

const gradeNameMap: Record<number, string> = {
  7: '初一',
  8: '初二',
  9: '初三',
}

// 科目色板 - 使用 CSS 变量
const subjectColors: Record<string, string> = {
  语文: 'var(--color-subject-语文)',
  数学: 'var(--color-subject-数学)',
  英语: 'var(--color-subject-英语)',
  物理: 'var(--color-subject-物理)',
  化学: 'var(--color-subject-化学)',
  道法: 'var(--color-subject-道法)',
  历史: 'var(--color-subject-历史)',
}

const defaultSubjects = [
  { name: '语文', color: 'var(--color-subject-语文)', icon: '📚' },
  { name: '数学', color: 'var(--color-subject-数学)', icon: '📐' },
  { name: '英语', color: 'var(--color-subject-英语)', icon: '📖' },
  { name: '物理', color: 'var(--color-subject-物理)', icon: '⚡' },
  { name: '化学', color: 'var(--color-subject-化学)', icon: '🧪' },
  { name: '道法', color: 'var(--color-subject-道法)', icon: '⚖️' },
  { name: '历史', color: 'var(--color-subject-历史)', icon: '🏛️' },
]

export default function HomePage() {
  const [chapters, setChapters] = useState<ChapterItem[]>([])
  const [loading, setLoading] = useState(true)
  const { user, logout } = useAuthStore()
  const navigate = useNavigate()
  const screens = useBreakpoint()

  useEffect(() => {
    fetchChapters()
  }, [])

  const fetchChapters = async () => {
    try {
      const res = await getChapters() as ChaptersResponse | { data: ChaptersResponse }
      let data: ChapterItem[] = []
      if (Array.isArray(res)) {
        data = res
      } else if (res && 'chapters' in res && Array.isArray(res.chapters)) {
        data = res.chapters
      } else if (res && 'data' in res && res.data && 'chapters' in (res.data as object) && Array.isArray((res.data as ChaptersResponse).chapters)) {
        data = (res.data as ChaptersResponse).chapters
      }
      setChapters(data)
    } catch (err: any) {
      console.warn('章节接口未实现或请求失败:', err.message)
      setChapters([])
    } finally {
      setLoading(false)
    }
  }

  const handleLogout = () => {
    logout()
    message.success('已退出登录')
    navigate('/login')
  }

  // 按年级分组
  const gradeMap: Record<number, Record<string, { color: string; icon: string }>> = {}
  for (const ch of chapters) {
    const grade = Number(ch.grade)
    const name = ch.subject || ch.name
    if (!gradeMap[grade]) gradeMap[grade] = {}
    if (!gradeMap[grade][name]) {
      gradeMap[grade][name] = {
        color: subjectColors[name] || 'var(--color-primary)',
        icon: defaultSubjects.find((s) => s.name === name)?.icon || '📚',
      }
    }
  }
  const sortedGrades = Object.keys(gradeMap).map(Number).sort()

  const displayName = user?.nickname || user?.phone?.slice(-4) || '同学'

  const tabItems = [
    {
      key: 'home',
      label: <span><HomeOutlined /> 首页</span>,
      children: (
        <div style={{ padding: '1rem 0' }}>
          {/* 欢迎横幅 */}
          <Card
            style={{
              borderRadius: 'var(--radius-lg)',
              marginBottom: '1.5rem',
              background: 'linear-gradient(135deg, var(--color-primary) 0%, var(--color-primary-dark) 100%)',
              border: 'none',
            }}
            styles={{ body: { padding: '1.5rem' } }}
          >
            <div style={{ textAlign: 'center', color: 'white' }}>
              <Title level={3} style={{ color: 'white', margin: '0 0 0.5rem 0' }}>
                🎓 欢迎回来，{displayName}
              </Title>
              <Text style={{ color: 'rgba(255,255,255,0.85)' }}>
                专注考试提分，让每一个学生都能有好成绩
              </Text>
            </div>
          </Card>

          {/* 今日进度 */}
          <Card style={{ borderRadius: 'var(--radius-lg)', marginBottom: '1.5rem' }} styles={{ body: { padding: '1.25rem' } }}>
            <Text strong style={{ fontSize: '1rem' }}>今日学习进度</Text>
            <Progress percent={60} strokeColor="var(--color-primary)" style={{ marginTop: '0.75rem' }} status="active" />
            <div style={{ display: 'flex', justifyContent: 'space-between', marginTop: '0.5rem' }}>
              <Text type="secondary" style={{ fontSize: '0.85rem' }}>已完成：9/15 道题</Text>
              <Text type="secondary" style={{ fontSize: '0.85rem' }}>学习时长：45分钟</Text>
            </div>
          </Card>

          {/* 年级+科目列表 - 响应式网格 */}
          {loading ? (
            <div style={{ textAlign: 'center', padding: '3rem' }}><Spin size="large" /></div>
          ) : (
            sortedGrades.length === 0 ? (
              <Card style={{ borderRadius: 'var(--radius-lg)', textAlign: 'center' }} styles={{ body: { padding: '3rem 2rem' } }}>
                <div style={{ fontSize: '4rem', marginBottom: '1rem' }}>📚</div>
                <Title level={5} style={{ color: '#64748B', margin: '0 0 0.5rem 0' }}>暂未开放学习内容</Title>
                <Text type="secondary" style={{ display: 'block', marginBottom: '1.5rem' }}>请稍后再来或联系老师</Text>
                <Button type="primary" onClick={() => navigate('/practice')} style={{ background: 'var(--color-primary)', borderRadius: 'var(--radius-md)', border: 'none' }}>
                  去练习中心
                </Button>
              </Card>
            ) : (
              sortedGrades.map(grade => {
                const subjects = Object.entries(gradeMap[grade])
                const gradeLabel = gradeNameMap[grade] || `年级${grade}`
                return (
                  <div key={grade} style={{ marginBottom: '1.5rem' }}>
                    <Title level={5} style={{ marginBottom: '0.75rem' }}>{gradeLabel}</Title>
                    <div
                      className="bx-subject-grid"
                    >
                      {subjects.map(([name, info]) => (
                        <Card
                          key={name}
                          hoverable
                          className="subject-card"
                          styles={{ body: { padding: '1.25rem 1rem' } }}
                          onClick={() => navigate(`/select-type?subject=${encodeURIComponent(name)}`)}
                        >
                          <div style={{ fontSize: '2rem', marginBottom: '0.5rem', lineHeight: 1 }}>{info.icon}</div>
                          <Text strong style={{ fontSize: '1rem', display: 'block' }}>{name}</Text>
                        </Card>
                      ))}
                    </div>
                  </div>
                )
              })
            )
          )}

          {/* 学习成就 */}
          <Card style={{ borderRadius: 'var(--radius-lg)', marginTop: '1.5rem' }} styles={{ body: { padding: '1.25rem' } }}>
            <div style={{ display: 'flex', alignItems: 'center', marginBottom: '1rem' }}>
              <TrophyOutlined style={{ fontSize: '1.25rem', color: 'var(--color-warning)', marginRight: '0.5rem' }} />
              <Text strong style={{ fontSize: '1rem' }}>学习成就</Text>
            </div>
            <div style={{ display: 'flex', gap: '1rem', flexWrap: 'wrap' }}>
              {[
                { label: '连续打卡', value: '7天', icon: '📅' },
                { label: '错题本', value: '23道', icon: '📕' },
                { label: '解题', value: '156道', icon: '🧮' },
              ].map((item, idx) => (
                <Badge
                  key={idx}
                  count={
                    <span style={{
                      background: 'linear-gradient(135deg, var(--color-primary) 0%, var(--color-primary-dark) 100%)',
                      borderRadius: 'var(--radius-sm)',
                      padding: '0.25rem 0.75rem',
                      fontSize: '0.8rem',
                      color: 'white',
                    }}>
                      {item.icon} {item.value}
                    </span>
                  }
                />
              ))}
            </div>
          </Card>
        </div>
      ),
    },
    {
      key: 'practice',
      label: <span><EditOutlined /> 练习</span>,
      children: (
        <div style={{ padding: '1rem 0' }}>
          <Card style={{ borderRadius: 'var(--radius-lg)' }} styles={{ body: { padding: '1.5rem' } }}>
            <Title level={4} style={{ margin: '0 0 1rem 0' }}>练习中心</Title>
            <Text type="secondary">选择章节开始练习，提高考试成绩</Text>
          </Card>
        </div>
      ),
    },
    {
      key: 'achievement',
      label: <span><TrophyOutlined /> 成就</span>,
      children: (
        <div style={{ padding: '1rem 0' }}>
          <Card 
            hoverable 
            style={{ borderRadius: 'var(--radius-lg)', cursor: 'pointer' }}
            onClick={() => navigate('/achievements')}
            styles={{ body: { padding: '1.5rem', textAlign: 'center' } }}
          >
            <TrophyOutlined style={{ fontSize: '3rem', color: 'var(--color-warning)', marginBottom: '1rem' }} />
            <Title level={5} style={{ margin: '0.5rem 0' }}>查看学习成就</Title>
            <Text type="secondary">解锁成就，获得勋章</Text>
          </Card>
        </div>
      ),
    },
    {
      key: 'profile',
      label: <span><UserOutlined /> 我的</span>,
      children: (
        <div style={{ padding: '1rem 0' }}>
          <Card style={{ borderRadius: 'var(--radius-lg)', marginBottom: '1rem' }} styles={{ body: { padding: '1.5rem' } }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '1rem', marginBottom: '1rem' }}>
              <UserOutlined style={{ fontSize: '2rem', color: 'var(--color-primary)' }} />
              <div>
                <Text strong style={{ fontSize: '1.1rem', display: 'block' }}>{user?.nickname || '同学'}</Text>
                <Text type="secondary">{user?.phone || ''}</Text>
              </div>
            </div>
          </Card>
          
          <Space direction="vertical" style={{ width: '100%' }} size="middle">
            <Card hoverable style={{ borderRadius: 'var(--radius-lg)', cursor: 'pointer' }} onClick={() => navigate('/wrong-answers')}>
              <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
                <BookOutlined style={{ fontSize: '1.5rem', color: 'var(--color-danger)' }} />
                <Text>错题本</Text>
              </div>
            </Card>
            
            <Card hoverable style={{ borderRadius: 'var(--radius-lg)', cursor: 'pointer' }} onClick={() => navigate('/achievements')}>
              <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
                <TrophyOutlined style={{ fontSize: '1.5rem', color: 'var(--color-warning)' }} />
                <Text>学习成就</Text>
              </div>
            </Card>
            
            <Card hoverable style={{ borderRadius: 'var(--radius-lg)', cursor: 'pointer' }} onClick={() => navigate('/pets')}>
              <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
                <StarOutlined style={{ fontSize: '1.5rem', color: '#8b5cf6' }} />
                <Text>我的宠物</Text>
              </div>
            </Card>
            
            <Button type="primary" danger block size="large" onClick={handleLogout} style={{ borderRadius: 'var(--radius-md)', marginTop: '1rem' }}>
              退出登录
            </Button>
          </Space>
        </div>
      ),
    },
  ]

  return (
    <Layout style={{ minHeight: '100vh', background: 'var(--color-bg-page)' }}>
      <Header
        style={{
          background: 'white',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
          padding: '0 1.5rem',
          boxShadow: '0 2px 8px rgba(0,0,0,0.06)',
          position: 'sticky',
          top: 0,
          zIndex: 100,
          flexShrink: 0,
        }}
      >
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
          <span style={{ fontSize: '1.5rem' }}>🎓</span>
          <Title level={4} style={{ margin: 0, color: 'var(--color-primary)' }}>伴学网</Title>
        </div>
        <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
          <Text type="secondary" style={{ fontSize: '0.9rem' }}>{displayName}</Text>
          <Button
            type="text"
            icon={<LogoutOutlined />}
            onClick={handleLogout}
            style={{ color: '#999' }}
          >
            退出
          </Button>
        </div>
      </Header>

      <Content style={{ maxWidth: 800, margin: '0 auto', padding: '1rem' }}>
        <Tabs
          defaultActiveKey="home"
          items={tabItems}
          style={{ background: 'white', borderRadius: 'var(--radius-lg)', padding: '0 1rem' }}
        />
      </Content>
    </Layout>
  )
}