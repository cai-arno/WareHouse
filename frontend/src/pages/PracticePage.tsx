import { useState, useEffect } from 'react'
import { Layout, Card, Typography, Button, message, Progress, Space, Spin, Input } from 'antd'
import { ArrowLeftOutlined, CheckCircleOutlined, CloseCircleOutlined } from '@ant-design/icons'
import { useNavigate, useSearchParams } from 'react-router-dom'
import { getChapters, getQuestions } from '../api/auth'

const { Header, Content } = Layout
const { Title, Text } = Typography
const { TextArea } = Input

interface Question {
  id: string
  content: string
  options: Record<string, string>
  answer: string
  analysis?: string
  question_type?: string
}

interface ChapterItem {
  id: string
  name: string
  subject?: string
}

interface QuestionsResponse {
  total: number
  questions: any[]
}

interface Result {
  question_id: string
  content: string
  user_answer: string
  correct_answer: string
  is_correct: boolean
  analysis: string
}

export default function PracticePage() {
  const navigate = useNavigate()
  const [searchParams] = useSearchParams()

  const [questions, setQuestions] = useState<Question[]>([])
  const [currentIndex, setCurrentIndex] = useState(0)
  const [selectedAnswer, setSelectedAnswer] = useState<string | null>(null)
  const [userAnswer, setUserAnswer] = useState<string>('')
  const [showResult, setShowResult] = useState(false)
  const [results, setResults] = useState<Result[]>([])
  const [isFinished, setIsFinished] = useState(false)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  const subject = searchParams.get('subject') || ''
  const chapterIdParam = searchParams.get('chapter_id') || ''
  const questionTypeParam = searchParams.get('question_type') || ''

  useEffect(() => {
    if (!subject && !chapterIdParam) {
      setLoading(false)
      setError('缺少科目参数')
      return
    }

    const fetchData = async () => {
      try {
        let matchedId = ''

        if (chapterIdParam) {
          // 新流程：直接使用chapter_id
          matchedId = chapterIdParam
        } else {
          // 旧流程：通过subject查找chapter_id
          const chaptersRes = await getChapters() as any
          let chapters: ChapterItem[] = []
          if (Array.isArray(chaptersRes)) {
            chapters = chaptersRes
          } else if (chaptersRes?.chapters) {
            chapters = chaptersRes.chapters
          } else if (chaptersRes?.data?.chapters) {
            chapters = chaptersRes.data.chapters
          }

          const matched = chapters.find((ch: ChapterItem) => ch.subject === subject)
          if (!matched) {
            setError(`未找到科目"${subject}"对应的章节`)
            setLoading(false)
            return
          }
          matchedId = matched.id
        }

        const questionsRes = await getQuestions(matchedId, 20, questionTypeParam || undefined) as unknown as QuestionsResponse
        const apiQuestions = questionsRes?.questions || []

        const formatted: Question[] = apiQuestions.map((q: any) => {
          let options: Record<string, string> = {}
          if (q.options && typeof q.options === 'object') {
            if (Array.isArray(q.options)) {
              // 转换选项数组为对象：[{option_label: "A", option_content: "xxx"}] → {A: "xxx"}
              q.options.forEach((opt: any) => {
                if (opt.option_label && opt.option_content) {
                  options[opt.option_label] = opt.option_content
                }
              })
            } else if (Object.keys(q.options).length > 0) {
              options = q.options
            }
          } else if (q.option_a) {
            options = { A: q.option_a, B: q.option_b, C: q.option_c, D: q.option_d }
          } else if (q.content) {
            // 解析content中的选项：格式如"字音...）。B. 庇护(bì) 粗犷(guǎng)  静谧(mì)  档案(dǎng)"
            const separatorPos = q.content.indexOf('）。')
            if (separatorPos !== -1) {
              const optionsPart = q.content.substring(separatorPos + 1).trim()
              const firstMatch = optionsPart.match(/([A-D])\.\s*/)
              if (firstMatch) {
                const firstLetter = firstMatch[1]
                const afterFirst = optionsPart.substring(firstMatch.index! + firstMatch[0].length)
                const parts = afterFirst.split(/\s{2,}/).filter((p: string) => p.trim())
                const letters = ['A', 'B', 'C', 'D']
                parts.forEach((part: string, idx: number) => {
                  const letterIndex = letters.indexOf(firstLetter) + idx
                  if (letterIndex < 4) options[letters[letterIndex]] = part.trim()
                })
              }
            }
          }

          let answer = q.answer || ''
          if (answer && answer.length === 1 && /[A-D]/.test(answer.toUpperCase())) {
            answer = answer.toUpperCase()
          } else if (answer && answer.startsWith('选项')) {
            const num = parseInt(answer.replace('选项', ''), 10)
            if (num >= 1 && num <= 4) {
              answer = String.fromCharCode(64 + num)
            }
          }

          return {
            id: q.id || String(Math.random()),
            content: q.content?.split('。')[0] + '。' || '',
            options,
            answer,
            analysis: q.analysis || q.explanation || '',
            question_type: q.question_type,
          }
        })

        setQuestions(formatted)
      } catch (err: any) {
        setError(err.message || '加载题目失败')
      } finally {
        setLoading(false)
      }
    }

    fetchData()
  }, [subject, chapterIdParam, questionTypeParam])

  const handleSelectAnswer = (optionKey: string) => {
    if (showResult) return
    setSelectedAnswer(optionKey)
    setShowResult(true)
    
    const currentQ = questions[currentIndex]
    const isCorrect = optionKey === currentQ.answer
    setResults(prev => [...prev, {
      question_id: currentQ.id,
      content: currentQ.content,
      user_answer: optionKey,
      correct_answer: currentQ.answer,
      is_correct: isCorrect,
      analysis: currentQ.analysis || '',
    }])
  }

  const handleNext = () => {
    if (currentIndex < questions.length - 1) {
      setCurrentIndex(prev => prev + 1)
      setSelectedAnswer(null)
      setUserAnswer('')
      setShowResult(false)
    } else {
      setIsFinished(true)
    }
  }

  // 填空题提交答案
  const handleSubmitFillBlank = () => {
    if (showResult || !userAnswer.trim()) return
    setShowResult(true)
    
    const currentQ = questions[currentIndex]
    const isCorrect = userAnswer.trim() === currentQ.answer.trim()
    setResults(prev => [...prev, {
      question_id: currentQ.id,
      content: currentQ.content,
      user_answer: userAnswer,
      correct_answer: currentQ.answer,
      is_correct: isCorrect,
      analysis: currentQ.analysis || '',
    }])
  }

  const handleGoWrongAnswers = () => {
    navigate('/wrong-answers', { state: { results } })
  }

  const handleGoHome = () => {
    navigate('/home')
  }

  const correctCount = results.filter(r => r.is_correct).length
  const total = results.length

  if (isFinished) {
    return (
      <Layout style={{ minHeight: '100vh', background: 'var(--color-bg-page)' }}>
        <Header style={{ background: 'white', display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: '0 1.5rem', boxShadow: '0 2px 8px rgba(0,0,0,0.06)', position: 'sticky', top: 0, zIndex: 100, flexShrink: 0 }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
            <span style={{ fontSize: '1.5rem' }}>🎓</span>
            <Title level={4} style={{ margin: 0, color: 'var(--color-primary)' }}>伴学网</Title>
          </div>
        </Header>
        <Content style={{ maxWidth: 600, margin: '0 auto', padding: '2rem 1rem' }}>
          <Card style={{ borderRadius: 'var(--radius-lg)', textAlign: 'center' }} styles={{ body: { padding: '3rem 2rem' } }}>
            <CheckCircleOutlined style={{ fontSize: '4rem', color: 'var(--color-success)', marginBottom: '1rem' }} />
            <Title level={2} style={{ color: 'var(--color-primary)', margin: '0 0 0.5rem 0' }}>练习完成</Title>
            <div style={{ fontSize: '2.5rem', fontWeight: 700, color: 'var(--color-primary)', margin: '1rem 0' }}>{total}</div>
            <Text type="secondary" style={{ display: 'block', marginBottom: '2rem' }}>共 {total} 题，正确 {correctCount} 题</Text>
            <Space size="large">
              <Button type="primary" size="large" onClick={handleGoWrongAnswers} style={{ background: 'var(--color-primary)', borderRadius: 'var(--radius-md)' }}>
                查看错题
              </Button>
              <Button size="large" onClick={handleGoHome} style={{ borderRadius: 'var(--radius-md)' }}>
                返回首页
              </Button>
            </Space>
          </Card>
        </Content>
      </Layout>
    )
  }

  if (loading) {
    return (
      <Layout style={{ minHeight: '100vh', background: 'var(--color-bg-page)' }}>
        <Header style={{ background: 'white', display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: '0 1.5rem', boxShadow: '0 2px 8px rgba(0,0,0,0.06)', position: 'sticky', top: 0, zIndex: 100, flexShrink: 0 }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
            <span style={{ fontSize: '1.5rem' }}>🎓</span>
            <Title level={4} style={{ margin: 0, color: 'var(--color-primary)' }}>伴学网</Title>
          </div>
        </Header>
        <Content style={{ maxWidth: 600, margin: '0 auto', padding: '2rem 1rem' }}>
          <div style={{ textAlign: 'center', padding: '3rem' }}>
            <Spin size="large" />
            <Text style={{ display: 'block', marginTop: '1rem' }}>加载题目中...</Text>
          </div>
        </Content>
      </Layout>
    )
  }

  if (error) {
    return (
      <Layout style={{ minHeight: '100vh', background: 'var(--color-bg-page)' }}>
        <Header style={{ background: 'white', display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: '0 1.5rem', boxShadow: '0 2px 8px rgba(0,0,0,0.06)', position: 'sticky', top: 0, zIndex: 100, flexShrink: 0 }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
            <span style={{ fontSize: '1.5rem' }}>🎓</span>
            <Title level={4} style={{ margin: 0, color: 'var(--color-primary)' }}>伴学网</Title>
          </div>
        </Header>
        <Content style={{ maxWidth: 600, margin: '0 auto', padding: '2rem 1rem' }}>
          <Card style={{ borderRadius: 'var(--radius-lg)', textAlign: 'center' }} styles={{ body: { padding: '3rem 2rem' } }}>
            <div style={{ fontSize: '4rem', marginBottom: '1rem' }}>📚</div>
            <Title level={4} style={{ color: '#64748B', margin: '0 0 0.5rem 0' }}>加载失败</Title>
            <Text type="secondary" style={{ fontSize: '0.95rem', display: 'block', marginBottom: '2rem' }}>{error}</Text>
            <Button type="primary" onClick={handleGoHome} style={{ background: 'var(--color-primary)', borderRadius: 'var(--radius-md)' }}>
              返回首页
            </Button>
          </Card>
        </Content>
      </Layout>
    )
  }

  if (questions.length === 0) {
    return (
      <Layout style={{ minHeight: '100vh', background: 'var(--color-bg-page)' }}>
        <Header style={{ background: 'white', display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: '0 1.5rem', boxShadow: '0 2px 8px rgba(0,0,0,0.06)', position: 'sticky', top: 0, zIndex: 100, flexShrink: 0 }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
            <span style={{ fontSize: '1.5rem' }}>🎓</span>
            <Title level={4} style={{ margin: 0, color: 'var(--color-primary)' }}>伴学网</Title>
          </div>
        </Header>
        <Content style={{ maxWidth: 600, margin: '0 auto', padding: '2rem 1rem' }}>
          <Card style={{ borderRadius: 'var(--radius-lg)', textAlign: 'center' }} styles={{ body: { padding: '3rem 2rem' } }}>
            <div style={{ fontSize: '4rem', marginBottom: '1rem' }}>📚</div>
            <Title level={4} style={{ color: '#64748B', margin: '0 0 0.5rem 0' }}>暂无练习题目</Title>
            <Text type="secondary" style={{ fontSize: '0.95rem', display: 'block', marginBottom: '2rem' }}>
              暂时没有可用的练习题目，请稍后再来或联系老师添加内容
            </Text>
            <Button type="primary" onClick={handleGoHome} style={{ background: 'var(--color-primary)', borderRadius: 'var(--radius-md)' }}>
              返回首页
            </Button>
          </Card>
        </Content>
      </Layout>
    )
  }

  const currentQuestion = questions[currentIndex]
  const progress = Math.round(((currentIndex + 1) / questions.length) * 100)

  // 判断当前题目是否为填空题
  const isFillBlank = currentQuestion.question_type === 'fill_blank' || Object.keys(currentQuestion.options).length === 0

  return (
    <Layout style={{ minHeight: '100vh', background: 'var(--color-bg-page)' }}>
      <Header style={{ background: 'white', display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: '0 1.5rem', boxShadow: '0 2px 8px rgba(0,0,0,0.06)', position: 'sticky', top: 0, zIndex: 100, flexShrink: 0 }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
          <Button type="text" icon={<ArrowLeftOutlined />} onClick={handleGoHome} style={{ color: '#64748B' }}>
            返回
          </Button>
          <span style={{ fontSize: '1.5rem' }}>🎓</span>
          <Title level={4} style={{ margin: 0, color: 'var(--color-primary)' }}>伴学网</Title>
        </div>
        <Text type="secondary" style={{ fontSize: '0.9rem' }}>{currentIndex + 1} / {questions.length}</Text>
      </Header>

      <Content style={{ maxWidth: 600, margin: '0 auto', padding: '1.5rem 1rem' }}>
        <Progress percent={progress} showInfo={false} strokeColor="var(--color-primary)" style={{ marginBottom: '1.5rem' }} />
        
        <Card style={{ borderRadius: 'var(--radius-lg)', marginBottom: '1rem' }} styles={{ body: { padding: '1.5rem' } }}>
          <Text strong style={{ fontSize: '1.1rem' }}>题目 {currentIndex + 1}</Text>
        </Card>

        <Card style={{ borderRadius: 'var(--radius-lg)', marginBottom: '1.5rem' }} styles={{ body: { padding: '1.5rem' } }}>
          <Title level={4} style={{ margin: '0 0 1.5rem 0' }}>{currentQuestion.content}</Title>
          
          {/* 填空题：渲染输入框 */}
          {isFillBlank ? (
            <div>
              <TextArea
                rows={4}
                placeholder="请输入您的答案..."
                value={userAnswer}
                onChange={(e) => setUserAnswer(e.target.value)}
                disabled={showResult}
                style={{ marginBottom: '1rem', fontSize: '1rem' }}
              />
              {!showResult && (
                <Button
                  type="primary"
                  onClick={handleSubmitFillBlank}
                  disabled={!userAnswer.trim()}
                  style={{ background: 'var(--color-primary)', borderRadius: 'var(--radius-md)' }}
                >
                  提交答案
                </Button>
              )}
              {showResult && (
                <div style={{ marginTop: '1rem', padding: '1rem', background: userAnswer.trim() === currentQuestion.answer.trim() ? '#DCFCE7' : '#FEE2E2', borderRadius: 'var(--radius-md)', border: `2px solid ${userAnswer.trim() === currentQuestion.answer.trim() ? 'var(--color-success)' : 'var(--color-danger)'}` }}>
                  <Text strong style={{ color: userAnswer.trim() === currentQuestion.answer.trim() ? 'var(--color-success)' : 'var(--color-danger)' }}>
                    {userAnswer.trim() === currentQuestion.answer.trim() ? '✓ 回答正确！' : '✗ 回答错误'}
                  </Text>
                  <div style={{ marginTop: '0.5rem' }}>
                    <Text type="secondary">您的答案：</Text>
                    <Text style={{ display: 'block', marginTop: '0.25rem' }}>{userAnswer}</Text>
                  </div>
                  <div style={{ marginTop: '0.5rem' }}>
                    <Text type="secondary">正确答案：</Text>
                    <Text strong style={{ display: 'block', marginTop: '0.25rem', color: 'var(--color-success)' }}>{currentQuestion.answer}</Text>
                  </div>
                  <div style={{ textAlign: 'center', marginTop: '1.5rem' }}>
                    <Button
                      type="primary"
                      size="large"
                      onClick={handleNext}
                      style={{ background: 'var(--color-primary)', borderRadius: 'var(--radius-md)', minWidth: 200, height: 48, fontSize: '1rem' }}
                    >
                      {currentIndex < questions.length - 1 ? '下一题' : '完成'}
                    </Button>
                  </div>
                </div>
              )}
            </div>
          ) : (
          /* 选择题：渲染选项 */
          <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
            {Object.entries(currentQuestion.options).map(([optionKey, optionText]) => {
              let borderColor = 'var(--color-border)'
              let backgroundColor = 'white'
              
              if (showResult) {
                if (optionKey === currentQuestion.answer) {
                  borderColor = 'var(--color-success)'
                  backgroundColor = '#DCFCE7'
                } else if (optionKey === selectedAnswer && optionKey !== currentQuestion.answer) {
                  borderColor = 'var(--color-danger)'
                  backgroundColor = '#FEE2E2'
                }
              } else if (selectedAnswer === optionKey) {
                borderColor = 'var(--color-primary)'
              }

              return (
                <div
                  key={optionKey}
                  onClick={() => handleSelectAnswer(optionKey)}
                  style={{
                    padding: '1rem',
                    borderRadius: 'var(--radius-md)',
                    border: `2px solid ${borderColor}`,
                    background: backgroundColor,
                    cursor: showResult ? 'default' : 'pointer',
                    transition: 'all var(--transition-normal)',
                    display: 'flex',
                    alignItems: 'center',
                    gap: '1rem',
                  }}
                >
                  <div style={{
                    width: 32,
                    height: 32,
                    borderRadius: '50%',
                    background: selectedAnswer === optionKey || (showResult && optionKey === currentQuestion.answer)
                      ? (showResult && optionKey === currentQuestion.answer ? 'var(--color-success)' : showResult && optionKey === selectedAnswer ? 'var(--color-danger)' : 'var(--color-primary)')
                      : '#e5e7eb',
                    color: 'white',
                    display: 'flex',
                    alignItems: 'center',
                    justifyContent: 'center',
                    fontWeight: 600,
                    flexShrink: 0,
                  }}>
                  {/* 选项字母/图标 */}
                  {(() => {
                    if (showResult && optionKey === currentQuestion.answer) return <CheckCircleOutlined />
                    if (showResult && optionKey === selectedAnswer) return <CloseCircleOutlined />
                    return optionKey
                  })()}
                  </div>
                  <Text style={{ flex: 1 }}>{optionText as string}</Text>
                </div>
              )
            })}
          </div>
          )}
        </Card>

        {showResult && currentQuestion.question_type !== 'fill_blank' && Object.keys(currentQuestion.options).length > 0 && (
          <div style={{ textAlign: 'center' }}>
            <Button
              type="primary"
              size="large"
              onClick={handleNext}
              style={{ background: 'var(--color-primary)', borderRadius: 'var(--radius-md)', minWidth: 200, height: 48, fontSize: '1rem' }}
            >
              {currentIndex < questions.length - 1 ? '下一题' : '完成'}
            </Button>
          </div>
        )}
      </Content>
    </Layout>
  )
}