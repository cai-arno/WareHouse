import { useEffect, useState } from 'react'
import { Layout, Card, Typography, Button, Spin, Space } from 'antd'
import { ArrowLeftOutlined } from '@ant-design/icons'
import { useNavigate, useSearchParams } from 'react-router-dom'
import { getChapters } from '../api/auth'

const { Header, Content } = Layout
const { Title, Text } = Typography

interface ChapterItem {
  id: string
  name: string
  subject?: string
}

const questionTypes = [
  { key: 'single_choice', label: '单选题', icon: '📝', count: 3720 },
  { key: 'fill_blank', label: '填空题', icon: '✏️', count: 3486 },
  { key: 'multiple_choice', label: '多选题', icon: '☑️', count: 17 },
  { key: 'writing', label: '问答题', icon: '📖', count: 200 },
  { key: 'true_false', label: '判断题', icon: '✓', count: 73 },
]

export default function SelectTypePage() {
  const navigate = useNavigate()
  const [searchParams] = useSearchParams()
  const [loading, setLoading] = useState(true)
  const [chapterId, setChapterId] = useState<string | null>(null)

  const subject = searchParams.get('subject') || ''
  const chapterIdParam = searchParams.get('chapter_id')

  useEffect(() => {
    // 如果URL已有chapter_id，直接使用
    if (chapterIdParam) {
      setChapterId(chapterIdParam)
      setLoading(false)
      return
    }

    // 否则从章节列表查找
    const fetchChapter = async () => {
      try {
        const res = await getChapters() as any
        let chapters: ChapterItem[] = []
        if (Array.isArray(res)) {
          chapters = res
        } else if (res?.chapters) {
          chapters = res.chapters
        } else if (res?.data?.chapters) {
          chapters = res.data.chapters
        }

        const matched = chapters.find((ch: ChapterItem) => ch.subject === subject)
        if (matched) {
          setChapterId(matched.id)
        }
      } catch (err) {
        console.error('获取章节失败:', err)
      } finally {
        setLoading(false)
      }
    }

    fetchChapter()
  }, [subject, chapterIdParam])

  const handleSelectType = (questionType: string) => {
    if (chapterId) {
      navigate(`/practice?chapter_id=${chapterId}&question_type=${questionType}`)
    }
  }

  const handleGoBack = () => {
    navigate('/home')
  }

  if (loading) {
    return (
      <Layout style={{ minHeight: '100vh', background: 'var(--color-bg-page)' }}>
        <Header style={{ background: 'white', display: 'flex', alignItems: 'center', padding: '0 1.5rem', boxShadow: '0 2px 8px rgba(0,0,0,0.06)', position: 'sticky', top: 0, zIndex: 100 }}>
          <Button type="text" icon={<ArrowLeftOutlined />} onClick={handleGoBack} style={{ color: '#64748B' }}>
            返回
          </Button>
          <span style={{ fontSize: '1.5rem', marginLeft: '0.5rem' }}>🎓</span>
          <Title level={4} style={{ margin: '0 0 0 0.5rem', color: 'var(--color-primary)' }}>伴学网</Title>
        </Header>
        <Content style={{ maxWidth: 600, margin: '0 auto', padding: '2rem 1rem' }}>
          <div style={{ textAlign: 'center', padding: '3rem' }}>
            <Spin size="large" />
            <Text style={{ display: 'block', marginTop: '1rem' }}>加载中...</Text>
          </div>
        </Content>
      </Layout>
    )
  }

  if (!chapterId) {
    return (
      <Layout style={{ minHeight: '100vh', background: 'var(--color-bg-page)' }}>
        <Header style={{ background: 'white', display: 'flex', alignItems: 'center', padding: '0 1.5rem', boxShadow: '0 2px 8px rgba(0,0,0,0.06)', position: 'sticky', top: 0, zIndex: 100 }}>
          <Button type="text" icon={<ArrowLeftOutlined />} onClick={handleGoBack} style={{ color: '#64748B' }}>
            返回
          </Button>
          <span style={{ fontSize: '1.5rem', marginLeft: '0.5rem' }}>🎓</span>
          <Title level={4} style={{ margin: '0 0 0 0.5rem', color: 'var(--color-primary)' }}>伴学网</Title>
        </Header>
        <Content style={{ maxWidth: 600, margin: '0 auto', padding: '2rem 1rem' }}>
          <Card style={{ borderRadius: 'var(--radius-lg)', textAlign: 'center' }} styles={{ body: { padding: '3rem 2rem' } }}>
            <Text type="secondary">未找到对应章节</Text>
            <Button type="primary" onClick={handleGoBack} style={{ marginTop: '1rem', background: 'var(--color-primary)' }}>
              返回首页
            </Button>
          </Card>
        </Content>
      </Layout>
    )
  }

  return (
    <Layout style={{ minHeight: '100vh', background: 'var(--color-bg-page)' }}>
      <Header style={{ background: 'white', display: 'flex', alignItems: 'center', padding: '0 1.5rem', boxShadow: '0 2px 8px rgba(0,0,0,0.06)', position: 'sticky', top: 0, zIndex: 100 }}>
        <Button type="text" icon={<ArrowLeftOutlined />} onClick={handleGoBack} style={{ color: '#64748B' }}>
          返回
        </Button>
        <span style={{ fontSize: '1.5rem', marginLeft: '0.5rem' }}>🎓</span>
        <Title level={4} style={{ margin: '0 0 0 0.5rem', color: 'var(--color-primary)' }}>伴学网</Title>
      </Header>

      <Content style={{ maxWidth: 600, margin: '0 auto', padding: '2rem 1rem' }}>
        <Card style={{ borderRadius: 'var(--radius-lg)', marginBottom: '1.5rem' }} styles={{ body: { padding: '1.5rem' } }}>
          <Text type="secondary" style={{ fontSize: '0.9rem' }}>选择科目</Text>
          <Title level={3} style={{ margin: '0.5rem 0 0 0' }}>{subject}</Title>
        </Card>

        <Text strong style={{ fontSize: '1rem', display: 'block', marginBottom: '1rem' }}>选择题型</Text>

        <Space direction="vertical" style={{ width: '100%' }} size="middle">
          {questionTypes.map((type) => (
            <Card
              key={type.key}
              hoverable
              style={{ borderRadius: 'var(--radius-lg)', cursor: 'pointer' }}
              onClick={() => handleSelectType(type.key)}
              styles={{ body: { padding: '1.25rem' } }}
            >
              <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
                  <span style={{ fontSize: '2rem' }}>{type.icon}</span>
                  <Text strong style={{ fontSize: '1.1rem' }}>{type.label}</Text>
                </div>
                <Text type="secondary">{type.count}题</Text>
              </div>
            </Card>
          ))}
        </Space>
      </Content>
    </Layout>
  )
}
