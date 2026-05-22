import { useState, useEffect } from 'react'
import { Layout, Card, Typography, Button, Tag, Progress, Space, message, Spin, Tabs } from 'antd'
import { useNavigate } from 'react-router-dom'
import { TrophyOutlined, LockOutlined, CheckCircleOutlined, FireOutlined } from '@ant-design/icons'
import { getAchievements } from '../api/achievements'
import type { AchievementItem } from '../api/achievements'

const { Header, Content } = Layout
const { Title, Text, Paragraph } = Typography

const achievementCategories = [
  { key: 'all', label: '全部' },
  { key: 'learning', label: '学习' },
  { key: 'practice', label: '练习' },
  { key: 'streak', label: '连续' },
]

const achievementIcons: Record<string, string> = {
  'first_answer': '🎯',
  'ten_correct': '🔥',
  'three_day_streak': '📅',
  'perfect_score': '💯',
  'no_wrong': '✅',
  'study_master': '🏆',
}

// 根据成就ID判断分类
const getCategory = (id: string): string => {
  if (id.includes('streak') || id.includes('day')) return 'streak'
  if (id.includes('practice') || id.includes('answer')) return 'practice'
  if (id.includes('learn') || id.includes('master')) return 'learning'
  return 'learning'
}

export default function AchievementsPage() {
  const [achievements, setAchievements] = useState<AchievementItem[]>([])
  const [loading, setLoading] = useState(true)
  const [activeCategory, setActiveCategory] = useState('all')
  const navigate = useNavigate()

  useEffect(() => {
    fetchAchievements()
  }, [])

  const fetchAchievements = async () => {
    try {
      const res = await getAchievements()
      setAchievements(res.achievements || [])
    } catch (err) {
      message.error('加载成就失败')
    } finally {
      setLoading(false)
    }
  }

  const unlockedCount = achievements.filter((a) => a.is_unlocked).length
  const totalCount = achievements.length

  // 过滤成就列表
  const filteredAchievements = activeCategory === 'all'
    ? achievements
    : achievements.filter((a) => getCategory(a.id) === activeCategory)

  // 构建 Tab items
  const tabItems = achievementCategories.map((cat) => ({
    key: cat.key,
    label: cat.label,
    children: (
      <div style={{ padding: '1rem 0' }}>
        {loading ? (
          <div style={{ textAlign: 'center', padding: '3rem' }}>
            <Spin size="large" />
          </div>
        ) : filteredAchievements.length === 0 ? (
          <Card style={{ borderRadius: 'var(--radius-lg)', textAlign: 'center' }} styles={{ body: { padding: '3rem 2rem' } }}>
            <div style={{ fontSize: '4rem', marginBottom: '1rem' }}>🏆</div>
            <Title level={5} style={{ color: '#64748B', margin: '0 0 0.5rem 0' }}>暂无该分类成就</Title>
            <Text type="secondary" style={{ display: 'block', marginBottom: '1rem' }}>继续努力解锁更多成就</Text>
            <Button type="primary" onClick={() => navigate('/practice')} style={{ background: 'var(--color-primary)', borderRadius: 'var(--radius-md)', border: 'none' }}>
              开始练习
            </Button>
          </Card>
        ) : (
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))', gap: '1rem' }}>
            {filteredAchievements.map((achievement) => (
              <Card
                key={achievement.id}
                style={{
                  borderRadius: 'var(--radius-lg)',
                  border: achievement.is_unlocked ? '2px solid var(--color-warning)' : '1px solid rgba(0,0,0,0.1)',
                  background: achievement.is_unlocked
                    ? 'linear-gradient(135deg, #FEF3C7 0%, #FDE68A 100%)'
                    : '#F8FAFC',
                  opacity: achievement.is_unlocked ? 1 : 0.7,
                }}
                styles={{ body: { padding: '1.25rem' } }}
              >
                <div style={{ textAlign: 'center', marginBottom: '1rem' }}>
                  <div style={{
                    fontSize: '3rem',
                    marginBottom: '0.75rem',
                    filter: achievement.is_unlocked ? 'none' : 'grayscale(100%)',
                  }}>
                    {achievement.icon || achievementIcons[achievement.id] || '🏆'}
                  </div>
                  <Title level={5} style={{ margin: '0 0 0.5rem 0' }}>
                    {achievement.name}
                  </Title>
                  <Paragraph type="secondary" style={{ fontSize: '0.85rem', margin: 0 }}>
                    {achievement.description}
                  </Paragraph>
                </div>

                <div style={{ marginTop: '1rem' }}>
                  {achievement.is_unlocked ? (
                    <div style={{ textAlign: 'center' }}>
                      <Tag color="gold" icon={<CheckCircleOutlined />}>
                        已解锁
                      </Tag>
                      {achievement.unlocked_at && (
                        <Text type="secondary" style={{ fontSize: '0.75rem', display: 'block', marginTop: '0.5rem' }}>
                          解锁于 {new Date(achievement.unlocked_at).toLocaleDateString()}
                        </Text>
                      )}
                    </div>
                  ) : (
                    <div>
                      <Progress
                        percent={achievement.progress}
                        size="small"
                        strokeColor="var(--color-primary)"
                        format={(p) => `${p}%`}
                      />
                      <Text type="secondary" style={{ fontSize: '0.8rem' }}>
                        {achievement.criteria || '继续努力即可解锁'}
                      </Text>
                    </div>
                  )}
                </div>
              </Card>
            ))}
          </div>
        )}
      </div>
    ),
  }))

  return (
    <Layout style={{ minHeight: '100vh', background: 'var(--color-bg-page)' }}>
      <Header style={{ background: 'white', display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: '0 1.5rem', boxShadow: '0 2px 8px rgba(0,0,0,0.06)', position: 'sticky', top: 0, zIndex: 100, flexShrink: 0 }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
          <Button type="text" onClick={() => navigate('/home')} style={{ color: '#64748B' }}>
            ← 返回
          </Button>
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
            <span style={{ fontSize: '1.5rem' }}>🏆</span>
            <Title level={4} style={{ margin: 0, color: 'var(--color-warning)' }}>成就中心</Title>
          </div>
        </div>
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
          <FireOutlined style={{ color: 'var(--color-danger)' }} />
          <Text type="secondary" style={{ fontSize: '0.9rem' }}>
            {unlockedCount} / {totalCount} 已解锁
          </Text>
        </div>
      </Header>

      <Content style={{ maxWidth: 1000, margin: '0 auto', padding: '1.5rem 1rem' }}>
        <Card style={{ borderRadius: 'var(--radius-lg)', marginBottom: '1.5rem' }} styles={{ body: { padding: '1.5rem' } }}>
          <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
            <div>
              <Title level={5} style={{ margin: '0 0 0.5rem 0' }}>成就进度</Title>
              <Text type="secondary">继续努力，解锁更多成就</Text>
            </div>
            <div style={{ textAlign: 'center' }}>
              <Progress
                type="circle"
                percent={totalCount > 0 ? Math.round((unlockedCount / totalCount) * 100) : 0}
                strokeColor="var(--color-warning)"
                format={(p) => <span style={{ fontSize: '1.25rem', fontWeight: 700 }}>{p}%</span>}
              />
            </div>
          </div>
        </Card>

        <Card style={{ borderRadius: 'var(--radius-lg)' }} styles={{ body: { padding: '0 1rem' } }}>
          <Tabs
            activeKey={activeCategory}
            onChange={(key) => setActiveCategory(key)}
            items={tabItems}
          />
        </Card>
      </Content>
    </Layout>
  )
}