import { useState, useEffect } from 'react'
import { Layout, Card, Typography, Button, Tag, Collapse, Space, message, Spin } from 'antd'
import { useNavigate, useLocation } from 'react-router-dom'
import { ArrowLeftOutlined, EditOutlined, DeleteOutlined, ReloadOutlined } from '@ant-design/icons'
import apiClient from '../api/axios'

const { Header, Content } = Layout
const { Title, Text, Paragraph } = Typography

interface QuestionResult {
  question_id: string
  content: string
  user_answer: string
  correct_answer: string
  is_correct: boolean
  analysis: string
}

interface WrongAnswerItem {
  question_id: string
  chapter_id: string
  chapter_name: string
  content: string
  user_answer: string
  correct_answer: string
  analysis: string
  reviewed: boolean
}

const { Panel } = Collapse

export default function WrongAnswersPage() {
  const navigate = useNavigate()
  const location = useLocation()

  const [wrongAnswers, setWrongAnswers] = useState<WrongAnswerItem[]>([])
  const [loading, setLoading] = useState(false)
  const [deleteLoading, setDeleteLoading] = useState<string | null>(null)

  useEffect(() => {
    if (location.state?.results) {
      const results = location.state.results as QuestionResult[]
      const mapped: WrongAnswerItem[] = results.map((r) => ({
        question_id: r.question_id,
        chapter_id: '',
        chapter_name: '练习',
        content: r.content,
        user_answer: r.user_answer,
        correct_answer: r.correct_answer,
        analysis: r.analysis,
        reviewed: false,
      }))
      setWrongAnswers(mapped)
    } else {
      fetchWrongAnswers()
    }
  }, [])

  const fetchWrongAnswers = async () => {
    setLoading(true)
    try {
      const res: any = await apiClient.get('/practice/wrong-answers')
      setWrongAnswers(res?.wrong_questions || [])
    } catch (err) {
      console.error('获取错题失败:', err)
    } finally {
      setLoading(false)
    }
  }

  const handleBack = () => {
    navigate('/home')
  }

  const handleRetry = (item: WrongAnswerItem) => {
    message.info(`重新练习题目 ${item.question_id}`)
  }

  const handleDelete = async (questionId: string) => {
    setDeleteLoading(questionId)
    try {
      await apiClient.post(`/practice/wrong-answers/${questionId}/review`)
      setWrongAnswers(wrongAnswers.filter((q) => q.question_id !== questionId))
      message.success('已从错题本移除')
    } catch (err) {
      message.error('移除失败')
    } finally {
      setDeleteLoading(null)
    }
  }

  const handleClearAll = () => {
    setWrongAnswers([])
    message.success('已清空错题本')
  }

  const handleGoPractice = () => {
    navigate('/practice')
  }

  if (loading) {
    return (
      <Layout style={{ minHeight: '100vh', background: '#f0f2f5' }}>
        <Header style={{ background: 'white', display: 'flex', alignItems: 'center', padding: '0 1.5rem', boxShadow: '0 2px 8px rgba(0,0,0,0.06)' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
            <Button type="text" icon={<ArrowLeftOutlined />} onClick={handleBack} style={{ color: '#64748B' }}>
              返回
            </Button>
            <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
              <span style={{ fontSize: '1.5rem' }}>📕</span>
              <Title level={4} style={{ margin: 0, color: 'var(--color-danger)' }}>错题本</Title>
            </div>
          </div>
        </Header>
        <Content style={{ maxWidth: 900, margin: '0 auto', padding: '1.5rem 1rem' }}>
          <div style={{ textAlign: 'center', padding: '3rem' }}>
            <Spin size="large" tip="加载中..." />
          </div>
        </Content>
      </Layout>
    )
  }

  return (
    <Layout style={{ minHeight: '100vh', background: '#f0f2f5' }}>
      <Header style={{ background: 'white', display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: '0 1.5rem', boxShadow: '0 2px 8px rgba(0,0,0,0.06)', position: 'sticky', top: 0, zIndex: 100 }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
          <Button type="text" icon={<ArrowLeftOutlined />} onClick={handleBack} style={{ color: '#64748B' }}>
            返回
          </Button>
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
            <span style={{ fontSize: '1.5rem' }}>📕</span>
            <Title level={4} style={{ margin: 0, color: 'var(--color-danger)' }}>错题本</Title>
          </div>
        </div>
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
          <Text type="secondary" style={{ fontSize: '0.9rem' }}>共 {wrongAnswers.length} 道错题</Text>
          {wrongAnswers.length > 0 && (
            <Button type="text" danger onClick={handleClearAll} icon={<DeleteOutlined />}>
              清空
            </Button>
          )}
        </div>
      </Header>

      <Content style={{ maxWidth: 900, margin: '0 auto', padding: '1.5rem 1rem' }}>
        {wrongAnswers.length === 0 ? (
          <Card style={{ borderRadius: 'var(--radius-lg)', textAlign: 'center' }} styles={{ body: { padding: '3rem 2rem' } }}>
            <div style={{ fontSize: '4rem', marginBottom: '1rem' }}>🎉</div>
            <Title level={4} style={{ color: 'var(--color-success)', margin: '0 0 0.5rem 0' }}>太棒了！暂无错题</Title>
            <Text type="secondary" style={{ fontSize: '0.95rem', display: 'block', marginBottom: '2rem' }}>
              继续保持，做题全对！
            </Text>
            <Space size="large">
              <Button type="primary" onClick={handleGoPractice} icon={<EditOutlined />} style={{ background: 'var(--color-primary)', borderRadius: 'var(--radius-md)', border: 'none' }}>
                开始练习
              </Button>
              <Button onClick={handleBack} style={{ borderRadius: 'var(--radius-md)' }}>
                返回首页
              </Button>
            </Space>
          </Card>
        ) : (
          <>
            <Card style={{ borderRadius: 'var(--radius-lg)', marginBottom: '1.5rem', background: 'linear-gradient(135deg, #FEF3C7 0%, #FDE68A 100%)' }} styles={{ body: { padding: '1.25rem' } }}>
              <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
                <div>
                  <Text strong style={{ fontSize: '1.1rem', color: '#92400E' }}>
                    💡 学习小贴士
                  </Text>
                  <Paragraph style={{ margin: '0.5rem 0 0 0', color: '#92400E', fontSize: '0.9rem' }}>
                    错题是最好的学习资源！建议每天复习错题，巩固知识点。
                  </Paragraph>
                </div>
                <Button
                  type="primary"
                  onClick={handleGoPractice}
                  icon={<ReloadOutlined />}
                  style={{ background: 'var(--color-warning)', border: 'none', borderRadius: 'var(--radius-sm)' }}
                >
                  继续练习
                </Button>
              </div>
            </Card>

            <Collapse
              defaultActiveKey={wrongAnswers.map((q) => q.question_id)}
              style={{ background: 'transparent', border: 'none' }}
            >
              {wrongAnswers.map((item, index) => (
                <Panel
                  key={item.question_id}
                  header={
                    <div style={{ display: 'flex', alignItems: 'center', gap: '1rem', width: '100%' }}>
                      <div style={{
                        width: 28,
                        height: 28,
                        borderRadius: '50%',
                        background: 'var(--color-danger)',
                        color: 'white',
                        display: 'flex',
                        alignItems: 'center',
                        justifyContent: 'center',
                        fontWeight: 600,
                        fontSize: '0.85rem',
                      }}>
                        {index + 1}
                      </div>
                      <div style={{ flex: 1 }}>
                        <Text strong style={{ fontSize: '0.95rem' }}>{item.content.slice(0, 50)}...</Text>
                        <div style={{ marginTop: '0.25rem' }}>
                          <Tag color="default">{item.chapter_name || '练习'}</Tag>
                          {!item.reviewed && <Tag color="red">未复习</Tag>}
                          {item.reviewed && <Tag color="green">已复习</Tag>}
                        </div>
                      </div>
                    </div>
                  }
                  style={{
                    background: 'white',
                    borderRadius: 'var(--radius-md)',
                    marginBottom: '0.75rem',
                    border: '1px solid rgba(0,0,0,0.1)',
                    overflow: 'hidden',
                  }}
                >
                  <Card
                    style={{
                      borderRadius: 'var(--radius-md)',
                      background: '#FEF3C7',
                      border: '1px solid var(--color-warning)',
                    }}
                    styles={{ body: { padding: '1.25rem' } }}
                  >
                    <Paragraph strong style={{ fontSize: '1.05rem', marginBottom: '1rem' }}>
                      题目：{item.content}
                    </Paragraph>

                    <div style={{ marginBottom: '1rem' }}>
                      <Text type="secondary" style={{ fontSize: '0.9rem' }}>你的答案：</Text>
                      <div style={{
                        padding: '0.5rem 0.75rem',
                        borderRadius: 'var(--radius-sm)',
                        background: '#FEE2E2',
                        border: '2px solid var(--color-danger)',
                        marginTop: '0.25rem',
                        display: 'inline-block',
                      }}>
                        <Text style={{ fontSize: '0.95rem', color: '#DC2626' }}>{item.user_answer}</Text>
                      </div>
                    </div>

                    <div style={{ marginBottom: '1rem' }}>
                      <Text type="secondary" style={{ fontSize: '0.9rem' }}>正确答案：</Text>
                      <div style={{
                        padding: '0.5rem 0.75rem',
                        borderRadius: 'var(--radius-sm)',
                        background: '#DCFCE7',
                        border: '2px solid var(--color-success)',
                        marginTop: '0.25rem',
                        display: 'inline-block',
                      }}>
                        <Text style={{ fontSize: '0.95rem', color: '#16A34A' }}>{item.correct_answer}</Text>
                      </div>
                    </div>

                    {item.analysis && (
                      <div style={{ marginTop: '1rem', padding: '1rem', background: 'white', borderRadius: 'var(--radius-sm)', border: '1px solid rgba(0,0,0,0.08)' }}>
                        <Text strong style={{ color: '#059669', fontSize: '0.9rem' }}>📝 解析：</Text>
                        <Paragraph style={{ margin: '0.5rem 0 0 0', fontSize: '0.95rem' }}>
                          {item.analysis}
                        </Paragraph>
                      </div>
                    )}

                    <div style={{ marginTop: '1rem', display: 'flex', justifyContent: 'flex-end', gap: '0.75rem' }}>
                      <Button
                        size="small"
                        icon={<EditOutlined />}
                        onClick={() => handleRetry(item)}
                        style={{ borderRadius: 6, background: 'var(--color-info)', color: 'white', border: 'none' }}
                      >
                        重新练习
                      </Button>
                      <Button
                        size="small"
                        danger
                        icon={<DeleteOutlined />}
                        loading={deleteLoading === item.question_id}
                        onClick={() => handleDelete(item.question_id)}
                        style={{ borderRadius: 6 }}
                      >
                        移除
                      </Button>
                    </div>
                  </Card>
                </Panel>
              ))}
            </Collapse>
          </>
        )}
      </Content>
    </Layout>
  )
}