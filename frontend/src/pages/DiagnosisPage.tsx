import { useState, useEffect } from 'react'
import { Layout, Card, Typography, Button, message, Spin, Table, Tag, Space, Tabs, Progress, Row, Col } from 'antd'
import { ReloadOutlined, RadarChartOutlined, ThunderboltOutlined, HistoryOutlined, ShareAltOutlined } from '@ant-design/icons'
import { useNavigate } from 'react-router-dom'
import { useAuthStore } from '../stores/authStore'
import apiClient from '../api/axios'

const { Header, Content } = Layout
const { Title, Text, Paragraph } = Typography

// 类型定义
interface AbilityScores {
  understanding: number
  memory: number
  calculation: number
  application: number
  analysis: number
  innovation: number
}

interface DiagnosisData {
  id: string
  scores: AbilityScores
  total_score: number
  created_at: string
}

interface RadarData {
  labels: string[]
  data: number[]
}

interface WeakAbility {
  name: string
  score: number
  level: string
}

interface WeaknessData {
  abilities: WeakAbility[]
}

interface Recommendation {
  subject: string
  chapter_id: string
  reason: string
}

interface RecommendData {
  recommendations: Recommendation[]
}

interface HistoryItem {
  id: string
  scores: AbilityScores
  total_score: number
  created_at: string
}

interface HistoryData {
  total: number
  diagnoses: HistoryItem[]
}

// 雷达图维度配置
const RADAR_INDICATORS = [
  { key: 'understanding', name: '理解', color: '#1890ff' },
  { key: 'memory', name: '记忆', color: '#52c41a' },
  { key: 'calculation', name: '计算', color: '#faad14' },
  { key: 'application', name: '应用', color: '#f5222d' },
  { key: 'analysis', name: '分析', color: '#722ed1' },
  { key: 'innovation', name: '创新', color: '#13c2c2' },
]

// 等级映射
const getLevelTag = (score: number): { color: string; text: string } => {
  if (score >= 85) return { color: 'green', text: '优秀' }
  if (score >= 70) return { color: 'cyan', text: '良好' }
  if (score >= 60) return { color: 'orange', text: '一般' }
  return { color: 'red', text: '待提升' }
}

export default function DiagnosisPage() {
  const navigate = useNavigate()
  const { token } = useAuthStore()
  const [loading, setLoading] = useState(true)
  const [rediagnosing, setRediagnosing] = useState(false)

  const [diagnosis, setDiagnosis] = useState<DiagnosisData | null>(null)
  const [weakPoints, setWeakPoints] = useState<WeaknessData | null>(null)
  const [recommendations, setRecommendations] = useState<RecommendData | null>(null)
  const [history, setHistory] = useState<HistoryData | null>(null)
  const [activeTab, setActiveTab] = useState('current')

  useEffect(() => {
    fetchAllData()
  }, [])

  const fetchAllData = async () => {
    if (!token) return
    setLoading(true)
    try {
      const headers = { Authorization: `Bearer ${token}` }

      const [diagRes, weakRes, recRes, histRes] = await Promise.all([
        apiClient.get('/ability/diagnosis', { headers }),
        apiClient.get('/ability/weak-points', { headers }),
        apiClient.get('/ability/recommend-exercises', { headers }),
        apiClient.get('/ability/history', { headers }),
      ])

      setDiagnosis(diagRes.data)
      setWeakPoints(weakRes.data)
      setRecommendations(recRes.data)
      setHistory(histRes.data)
    } catch (err: any) {
      message.error('加载能力诊断数据失败: ' + (err.message || '未知错误'))
    } finally {
      setLoading(false)
    }
  }

  const handleRediagnosis = async () => {
    if (!token) return
    setRediagnosing(true)
    try {
      const headers = { Authorization: `Bearer ${token}` }
      const res = await apiClient.post('/ability/rediagnosis', {}, { headers })
      setDiagnosis(res.data)
      message.success('重新诊断完成！')
      // 刷新所有数据
      fetchAllData()
    } catch (err: any) {
      message.error('重新诊断失败: ' + (err.message || '未知错误'))
    } finally {
      setRediagnosing(false)
    }
  }

  // 渲染雷达图（简化版，使用进度条）
  const renderRadarChart = (scores: AbilityScores) => {
    return (
      <Row gutter={[16, 16]}>
        {RADAR_INDICATORS.map((indicator) => {
          const value = scores[indicator.key as keyof AbilityScores] || 0
          return (
            <Col span={8} key={indicator.key}>
              <Card size="small" style={{ textAlign: 'center' }}>
                <Text strong>{indicator.name}</Text>
                <Progress
                  percent={value}
                  strokeColor={indicator.color}
                  format={(p) => `${p}分`}
                  style={{ marginTop: 8 }}
                />
                <Text type="secondary" style={{ fontSize: 12 }}>满分100</Text>
              </Card>
            </Col>
          )
        })}
      </Row>
    )
  }

  // 渲染总分卡片
  const renderTotalScore = (score: number) => {
    const level = getLevelTag(score)
    return (
      <Card style={{ textAlign: 'center', background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)', color: 'white' }}>
        <Title level={2} style={{ color: 'white', margin: 0 }}>{score}分</Title>
        <Tag color={level.color} style={{ marginTop: 8 }}>{level.text}</Tag>
        <div style={{ marginTop: 8, fontSize: 12, opacity: 0.8 }}>综合能力评分</div>
      </Card>
    )
  }

  // 历史记录列配置
  const historyColumns = [
    {
      title: '日期',
      dataIndex: 'created_at',
      key: 'created_at',
      render: (text: string) => new Date(text).toLocaleString('zh-CN'),
    },
    {
      title: '总分',
      dataIndex: 'total_score',
      key: 'total_score',
      render: (score: number) => {
        const level = getLevelTag(score)
        return <Tag color={level.color}>{score}分 - {level.text}</Tag>
      },
    },
    {
      title: '能力详情',
      key: 'scores',
      render: (_: any, record: HistoryItem) => (
        <Space size="small">
          {Object.entries(record.scores).map(([key, value]) => {
            const indicator = RADAR_INDICATORS.find((i) => i.key === key)
            return (
              <Tag key={key} color={indicator?.color}>
                {indicator?.name}: {value as number}
              </Tag>
            )
          })}
        </Space>
      ),
    },
  ]

  if (loading) {
    return (
      <Layout style={{ minHeight: '100vh' }}>
        <Header style={{ background: '#fff', display: 'flex', alignItems: 'center', padding: '0 24px' }}>
          <Title level={4} style={{ margin: 0 }}>能力诊断</Title>
        </Header>
        <Content style={{ display: 'flex', justifyContent: 'center', alignItems: 'center' }}>
          <Spin size="large" tip="加载中..." />
        </Content>
      </Layout>
    )
  }

  return (
    <Layout style={{ minHeight: '100vh' }}>
      <Header style={{ background: '#fff', display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: '0 24px' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 16 }}>
          <RadarChartOutlined style={{ fontSize: 24 }} />
          <Title level={4} style={{ margin: 0 }}>能力诊断中心</Title>
        </div>
        <Button
          type="primary"
          icon={<ReloadOutlined />}
          loading={rediagnosing}
          onClick={handleRediagnosis}
        >
          重新诊断
        </Button>
      </Header>

      <Content style={{ padding: 24 }}>
        <Tabs
          activeKey={activeTab}
          onChange={setActiveTab}
          items={[
            {
              key: 'current',
              label: (
                <span><RadarChartOutlined /> 当前诊断</span>
              ),
              children: diagnosis ? (
                <Row gutter={[24, 24]}>
                  <Col span={6}>
                    {renderTotalScore(diagnosis.total_score)}
                  </Col>
                  <Col span={18}>
                    <Card title="能力雷达图">
                      {renderRadarChart(diagnosis.scores)}
                    </Card>
                  </Col>
                </Row>
              ) : (
                <Card>暂无诊断数据，请点击"重新诊断"生成</Card>
              ),
            },
            {
              key: 'weakness',
              label: (
                <span><ThunderboltOutlined /> 弱项分析</span>
              ),
              children: weakPoints ? (
                <Row gutter={[16, 16]}>
                  {weakPoints.abilities.map((ability) => {
                    const indicator = RADAR_INDICATORS.find((i) => i.name === ability.name)
                    return (
                      <Col span={12} key={ability.name}>
                        <Card size="small">
                          <Space style={{ width: '100%', justifyContent: 'space-between' }}>
                            <Text strong>{ability.name}</Text>
                            <Tag color={indicator?.color}>{ability.level}</Tag>
                          </Space>
                          <Progress percent={ability.score} strokeColor={indicator?.color} showInfo={false} />
                          <Text type="secondary" style={{ fontSize: 12 }}>得分: {ability.score}分</Text>
                        </Card>
                      </Col>
                    )
                  })}
                </Row>
              ) : (
                <Card>暂无弱项数据</Card>
              ),
            },
            {
              key: 'recommend',
              label: (
                <span><ThunderboltOutlined /> 推荐练习</span>
              ),
              children: recommendations ? (
                <Card>
                  {recommendations.recommendations.map((rec, idx) => (
                    <Card.Grid key={idx} style={{ width: '50%', padding: 16 }}>
                      <Space direction="vertical" size="small">
                        <Text strong>{rec.subject}</Text>
                        <Text type="secondary">章节: {rec.chapter_id}</Text>
                        <Tag color="blue">{rec.reason}</Tag>
                        <Button
                          type="link"
                          onClick={() => navigate(`/practice?chapter_id=${rec.chapter_id}`)}
                        >
                          开始练习
                        </Button>
                      </Space>
                    </Card.Grid>
                  ))}
                </Card>
              ) : (
                <Card>暂无推荐</Card>
              ),
            },
            {
              key: 'history',
              label: (
                <span><HistoryOutlined /> 历史记录</span>
              ),
              children: history ? (
                <Table
                  columns={historyColumns}
                  dataSource={history.diagnoses}
                  rowKey="id"
                  pagination={{ pageSize: 5 }}
                />
              ) : (
                <Card>暂无历史记录</Card>
              ),
            },
          ]}
        />
      </Content>
    </Layout>
  )
}