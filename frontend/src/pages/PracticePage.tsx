import { useState, useEffect } from 'react'
import { Layout, Card, Progress, Typography, Button, Radio, Space, message, Spin, Select } from 'antd'
import { useNavigate, useSearchParams } from 'react-router-dom'
import { useAuthStore } from '../stores/authStore'
import apiClient from '../api/axios'

const { Header, Content } = Layout
const { Title, Text, Paragraph } = Typography

interface QuestionOption {
  id: string
  option_label: string
  option_content: string
}

interface Question {
  id: string
  content: string
  answer: string
  analysis: string | null
  difficulty: number | null
  question_type: string
  options: QuestionOption[]
  chapter_id: string
}

interface Chapter {
  id: string
  name: string
  subject: string
  grade: number
  order_index: number
}

interface QuestionResult {
  question_id: string
  content: string
  user_answer: string
  correct_answer: string
  is_correct: boolean
  analysis: string
}

interface PracticeSubmitResponse {
  practice_id: string
  total: number
  correct: number
  score: number
  is_passed: boolean
  results: QuestionResult[]
}

export default function PracticePage() {
  const [chapters, setChapters] = useState<Chapter[]>([])
  const [selectedChapterId, setSelectedChapterId] = useState<string>('')
  const [questions, setQuestions] = useState<Question[]>([])
  const [currentIndex, setCurrentIndex] = useState(0)
  const [selectedAnswer, setSelectedAnswer] = useState<string>('')
  const [showResult, setShowResult] = useState(false)
  const [isCorrect, setIsCorrect] = useState(false)
  const [practiceComplete, setPracticeComplete] = useState(false)
  const [practiceResult, setPracticeResult] = useState<PracticeSubmitResponse | null>(null)
  const [loading, setLoading] = useState(false)
  const [chapterLoading, setChapterLoading] = useState(false)
  const { user } = useAuthStore()
  const navigate = useNavigate()
  const [searchParams] = useSearchParams()
  const subjectParam = searchParams.get('subject')

  useEffect(() => {
    fetchChapters()
  }, [])

  useEffect(() => {
    if (subjectParam && chapters.length > 0) {
      const decodedSubject = decodeURIComponent(subjectParam)
      const filteredChapters = chapters.filter(ch => ch.subject === decodedSubject)
      if (filteredChapters.length > 0) {
        handleChapterChange(filteredChapters[0].id)
      }
    }
  }, [subjectParam, chapters])

  const fetchChapters = async () => {
    setChapterLoading(true)
    try {
      const res: any = await apiClient.get('/questions/chapters/list')
      const chapterList = res?.chapters || []
      setChapters(chapterList)
    } catch (err) {
      message.error('加载章节失败')
      console.error(err)
    } finally {
      setChapterLoading(false)
    }
  }

  const fetchQuestions = async (chapterId: string) => {
    setLoading(true)
    try {
      const res: any = await apiClient.get('/questions', { params: { chapter_id: chapterId } })
      const questionList = res?.questions || []
      setQuestions(questionList)
      if (questionList.length === 0) {
        message.warning('该章节暂无题目')
      }
    } catch (err) {
      message.error('加载题目失败')
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  const handleChapterChange = (chapterId: string) => {
    setSelectedChapterId(chapterId)
    setQuestions([])
    setCurrentIndex(0)
    setSelectedAnswer('')
    setShowResult(false)
    setPracticeComplete(false)
    setPracticeResult(null)
    if (chapterId) {
      fetchQuestions(chapterId)
    }
  }

  const currentQuestion = questions[currentIndex]
  const progress = questions.length > 0 ? ((currentIndex) / questions.length) * 100 : 0

  const handleSubmitAnswer = () => {
    if (!selectedAnswer) {
      message.warning('请选择一个答案')
      return
    }

    const correct = selectedAnswer === currentQuestion.answer
    setIsCorrect(correct)
    setShowResult(true)

    if (correct) {
      message.success('回答正确！')
    } else {
      message.error('回答错误')
    }
  }

  const handleNext = () => {
    if (currentIndex < questions.length - 1) {
      setCurrentIndex(currentIndex + 1)
      setSelectedAnswer('')
      setShowResult(false)
      setIsCorrect(false)
    } else {
      handleFinishPractice()
    }
  }

  const handleFinishPractice = async () => {
    const answers = questions.map((q) => ({
      question_id: q.id,
      answer: q.answer,
    }))

    try {
      const res = await apiClient.post('/practice/submit', {
        chapter_id: selectedChapterId,
        answers,
      }) as PracticeSubmitResponse

      setPracticeResult(res)
      setPracticeComplete(true)
    } catch (err: any) {
      message.error(err?.response?.data?.detail || '提交失败')
    }
  }

  const handleGoHome = () => {
    navigate('/home')
  }

  const handleGoWrongAnswers = () => {
    if (practiceResult) {
      const wrongResults = practiceResult.results.filter((r) => !r.is_correct)
      navigate('/wrong-answers', { state: { results: wrongResults } })
    }
  }

  if (practiceComplete && practiceResult) {
    const { total, correct, score } = practiceResult
    const wrongCount = total - correct

    return (
      <Layout style={{ minHeight: '100vh', background: '#f0f2f5' }}>
        <Header style={{ background: 'white', display: 'flex', alignItems: 'center', padding: '0 1.5rem', boxShadow: '0 2px 8px rgba(0,0,0,0.06)' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
            <span style={{ fontSize: '1.5rem' }}>🎓</span>
            <Title level={4} style={{ margin: 0, color: '#2563EB' }}>伴学网</Title>
          </div>
        </Header>
        <Content style={{ maxWidth: 600, margin: '80px auto', padding: '0 1rem' }}>
          <Card style={{ borderRadius: 16, textAlign: 'center' }} styles={{ body: { padding: '3rem 2rem' } }}>
            <div style={{ fontSize: '4rem', marginBottom: '1rem' }}>
              {score >= 80 ? '🎉' : score >= 60 ? '👍' : '💪'}
            </div>
            <Title level={2} style={{ color: '#2563EB', margin: '0 0 0.5rem 0' }}>练习完成</Title>
            <Text type="secondary" style={{ fontSize: '1rem' }}>
              {user?.nickname || '同学'} 今天的练习表现不错
            </Text>

            <div style={{ display: 'flex', justifyContent: 'center', gap: '3rem', margin: '2rem 0' }}>
              <div>
                <div style={{ fontSize: '2.5rem', fontWeight: 700, color: '#2563EB' }}>{total}</div>
                <Text type="secondary">完成题数</Text>
              </div>
              <div>
                <div style={{ fontSize: '2.5rem', fontWeight: 700, color: '#10B981' }}>{correct}</div>
                <Text type="secondary">正确题数</Text>
              </div>
              <div>
                <div style={{ fontSize: '2.5rem', fontWeight: 700, color: '#EF4444' }}>{wrongCount}</div>
                <Text type="secondary">错题数</Text>
              </div>
            </div>

            <Progress percent={score} strokeColor={score >= 60 ? '#10B981' : '#EF4444'} style={{ marginBottom: '2rem' }} />

            <Space size="large">
              {wrongCount > 0 && (
                <Button type="primary" size="large" onClick={handleGoWrongAnswers} style={{ background: '#2563EB', borderRadius: 8 }}>
                  查看错题本 ({wrongCount})
                </Button>
              )}
              <Button size="large" onClick={handleGoHome} style={{ borderRadius: 8 }}>
                返回首页
              </Button>
            </Space>
          </Card>
        </Content>
      </Layout>
    )
  }

  if (questions.length === 0 && !selectedChapterId) {
    return (
      <Layout style={{ minHeight: '100vh', background: '#f0f2f5' }}>
        <Header style={{ background: 'white', display: 'flex', alignItems: 'center', padding: '0 1.5rem', boxShadow: '0 2px 8px rgba(0,0,0,0.06)', position: 'sticky', top: 0, zIndex: 100 }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
            <span style={{ fontSize: '1.5rem' }}>🎓</span>
            <Title level={4} style={{ margin: 0, color: '#2563EB' }}>伴学网</Title>
          </div>
        </Header>
        <Content style={{ maxWidth: 800, margin: '0 auto', padding: '1.5rem 1rem' }}>
          <Card style={{ borderRadius: 16 }} styles={{ body: { padding: '2rem' } }}>
            <Title level={4} style={{ margin: '0 0 1.5rem 0' }}>选择章节开始练习</Title>

            {chapterLoading ? (
              <div style={{ textAlign: 'center', padding: '2rem' }}>
                <Spin size="large" />
              </div>
            ) : (
              <Select
                placeholder="请选择章节"
                style={{ width: '100%', marginBottom: '1rem' }}
                size="large"
                value={selectedChapterId || undefined}
                onChange={handleChapterChange}
                options={chapters.map((ch) => ({
                  value: ch.id,
                  label: `${ch.subject} - ${ch.name}`,
                }))}
              />
            )}

            {selectedChapterId && questions.length === 0 && !loading && (
              <div style={{ textAlign: 'center', padding: '2rem', color: '#64748B' }}>
                该章节暂无题目，请选择其他章节
              </div>
            )}
          </Card>
        </Content>
      </Layout>
    )
  }

  return (
    <Layout style={{ minHeight: '100vh', background: '#f0f2f5' }}>
      <Header style={{ background: 'white', display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: '0 1.5rem', boxShadow: '0 2px 8px rgba(0,0,0,0.06)', position: 'sticky', top: 0, zIndex: 100 }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
          <span style={{ fontSize: '1.5rem' }}>🎓</span>
          <Title level={4} style={{ margin: 0, color: '#2563EB' }}>伴学网</Title>
        </div>
        <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
          {loading ? <Spin size="small" /> : (
            <Text type="secondary" style={{ fontSize: '0.9rem' }}>
              {currentIndex + 1} / {questions.length}
            </Text>
          )}
        </div>
      </Header>

      <Content style={{ maxWidth: 800, margin: '0 auto', padding: '1.5rem 1rem' }}>
        {loading ? (
          <div style={{ textAlign: 'center', padding: '3rem' }}>
            <Spin size="large" tip="加载题目中..." />
          </div>
        ) : currentQuestion ? (
          <>
            <Progress percent={progress} showInfo={false} strokeColor="#2563EB" style={{ marginBottom: '1.5rem' }} />

            <Card style={{ borderRadius: 16, marginBottom: '1rem' }} styles={{ body: { padding: '1.5rem' } }}>
              <Paragraph style={{ fontSize: '1.1rem', marginBottom: '1.5rem', lineHeight: 1.8 }}>
                {currentQuestion.content}
              </Paragraph>

              <Radio.Group
                value={selectedAnswer}
                onChange={(e) => setSelectedAnswer(e.target.value)}
                style={{ width: '100%' }}
              >
                <Space direction="vertical" style={{ width: '100%' }}>
                  {currentQuestion.options.map((option, index) => {
                    const optionKey = String.fromCharCode(65 + index)
                    let bgColor = ''
                    let borderColor = 'rgba(0,0,0,0.1)'

                    if (showResult) {
                      if (optionKey === currentQuestion.answer) {
                        bgColor = '#DCFCE7'
                        borderColor = '#10B981'
                      } else if (optionKey === selectedAnswer && !isCorrect) {
                        bgColor = '#FEE2E2'
                        borderColor = '#EF4444'
                      }
                    } else if (selectedAnswer === optionKey) {
                      borderColor = '#2563EB'
                      bgColor = '#EFF6FF'
                    }

                    return (
                      <Card
                        key={option.id}
                        hoverable={!showResult}
                        onClick={() => !showResult && setSelectedAnswer(optionKey)}
                        style={{
                          borderRadius: 12,
                          background: bgColor || 'white',
                          border: `2px solid ${borderColor}`,
                          cursor: showResult ? 'default' : 'pointer',
                          transition: 'all 0.2s',
                        }}
                        styles={{ body: { padding: '1rem' } }}
                      >
                        <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
                          <div style={{
                            width: 32,
                            height: 32,
                            borderRadius: '50%',
                            background: selectedAnswer === optionKey || (showResult && optionKey === currentQuestion.answer) ? '#2563EB' : '#e5e7eb',
                            color: 'white',
                            display: 'flex',
                            alignItems: 'center',
                            justifyContent: 'center',
                            fontWeight: 600,
                          }}>
                            {optionKey}
                          </div>
                          <Text style={{ fontSize: '1rem' }}>{option.option_content}</Text>
                        </div>
                      </Card>
                    )
                  })}
                </Space>
              </Radio.Group>
            </Card>

            {showResult && (
              <Card
                style={{
                  borderRadius: 16,
                  marginBottom: '1rem',
                  background: isCorrect ? '#DCFCE7' : '#FEF3C7',
                  border: `2px solid ${isCorrect ? '#10B981' : '#F59E0B'}`,
                }}
                styles={{ body: { padding: '1.25rem' } }}
              >
                <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem', marginBottom: '0.75rem' }}>
                  <span style={{ fontSize: '1.5rem' }}>{isCorrect ? '✓' : '✗'}</span>
                  <Text strong style={{ fontSize: '1.1rem', color: isCorrect ? '#059669' : '#D97706' }}>
                    {isCorrect ? '回答正确！' : '回答错误'}
                  </Text>
                </div>
                {currentQuestion.analysis && (
                  <>
                    <Text type="secondary" style={{ fontSize: '0.9rem' }}>解析：</Text>
                    <Paragraph style={{ margin: '0.5rem 0 0 0', fontSize: '0.95rem' }}>
                      {currentQuestion.analysis}
                    </Paragraph>
                  </>
                )}
              </Card>
            )}

            <div style={{ display: 'flex', justifyContent: 'center' }}>
              {!showResult ? (
                <Button
                  type="primary"
                  size="large"
                  onClick={handleSubmitAnswer}
                  disabled={!selectedAnswer}
                  style={{ background: '#2563EB', borderRadius: 8, minWidth: 200, height: 48, fontSize: '1rem' }}
                >
                  提交答案
                </Button>
              ) : (
                <Button
                  type="primary"
                  size="large"
                  onClick={handleNext}
                  style={{ background: '#2563EB', borderRadius: 8, minWidth: 200, height: 48, fontSize: '1rem' }}
                >
                  {currentIndex < questions.length - 1 ? '下一题' : '完成练习'}
                </Button>
              )}
            </div>
          </>
        ) : null}
      </Content>
    </Layout>
  )
}