import { useState, useEffect } from 'react'
import { Layout, Card, Typography, Button, message, Spin, Space, Tag, Modal, Form, Input, Select, List, Popconfirm, Empty } from 'antd'
import { PlusOutlined, EditOutlined, DeleteOutlined, ShareAltOutlined, BookOutlined, NodeIndexOutlined, SnippetsOutlined, FormOutlined, EditOutlined as DraftIcon } from '@ant-design/icons'
import { useAuthStore } from '../stores/authStore'
import apiClient from '../api/axios'

const { Header, Content } = Layout
const { Title, Text, Paragraph } = Typography
const { TextArea } = Input

// 类型定义
interface NoteTemplate {
  type: string
  name: string
  description: string
}

interface NoteContent {
  cue?: string
  notes?: string
  summary?: string
  [key: string]: string | undefined
}

interface Note {
  id: string
  title: string
  content: NoteContent
  template_type: string
  share_code: string | null
  is_shared: boolean
  created_at: string
  updated_at: string
}

interface NotesListData {
  total: number
  notes: Note[]
}

interface ShareResponse {
  share_code: string
  share_url: string
}

// 模板配置
const TEMPLATE_CONFIG: Record<string, { icon: React.ReactNode; color: string; fields: { key: string; label: string; placeholder: string }[] }> = {
  cornell: {
    icon: <BookOutlined />,
    color: '#1890ff',
    fields: [
      { key: 'cue', label: '提示词 (Cue)', placeholder: '记录关键词、问题' },
      { key: 'notes', label: '笔记内容 (Notes)', placeholder: '详细记录课堂内容' },
      { key: 'summary', label: '总结 (Summary)', placeholder: '课后总结和反思' },
    ],
  },
  mindmap: {
    icon: <NodeIndexOutlined />,
    color: '#52c41a',
    fields: [
      { key: 'cue', label: '中心主题', placeholder: '输入中心主题' },
      { key: 'notes', label: '分支内容', placeholder: '输入分支内容，用|分隔多个分支' },
      { key: 'summary', label: '总结', placeholder: '整体总结' },
    ],
  },
  outline: {
    icon: <SnippetsOutlined />,
    color: '#faad14',
    fields: [
      { key: 'cue', label: '一级标题', placeholder: '输入章节标题' },
      { key: 'notes', label: '详细内容', placeholder: '输入详细内容' },
      { key: 'summary', label: '小结', placeholder: '章节小结' },
    ],
  },
  summary: {
    icon: <FormOutlined />,
    color: '#f5222d',
    fields: [
      { key: 'cue', label: '问题1', placeholder: '输入一个问题' },
      { key: 'notes', label: '答案1', placeholder: '输入对应答案' },
      { key: 'summary', label: '附加问题', placeholder: '输入附加问题（可选）' },
    ],
  },
  draft: {
    icon: <DraftIcon />,
    color: '#722ed1',
    fields: [
      { key: 'cue', label: '标题', placeholder: '随手记标题' },
      { key: 'notes', label: '内容', placeholder: '自由书写任何内容' },
      { key: 'summary', label: '标签', placeholder: '输入标签，用逗号分隔' },
    ],
  },
}

// 获取模板列表
const getTemplateList = () => [
  { type: 'cornell', name: '康奈尔笔记', description: '左侧记录提示词，右侧记录内容，底部总结' },
  { type: 'mindmap', name: '思维导图', description: '中心主题发散，展示相关知识点' },
  { type: 'outline', name: '大纲笔记', description: '层级分明的结构化笔记' },
  { type: 'summary', name: '总结笔记', description: '以问答形式整理知识点' },
  { type: 'draft', name: '草稿纸', description: '自由形式的随手记' },
]

export default function NotesPage() {
  const { token } = useAuthStore()
  const [loading, setLoading] = useState(true)
  const [notes, setNotes] = useState<Note[]>([])
  const [templates, setTemplates] = useState<NoteTemplate[]>([])

  // 模态框状态
  const [isModalOpen, setIsModalOpen] = useState(false)
  const [isViewModalOpen, setIsViewModalOpen] = useState(false)
  const [isShareModalOpen, setIsShareModalOpen] = useState(false)
  const [editingNote, setEditingNote] = useState<Note | null>(null)
  const [viewingNote, setViewingNote] = useState<Note | null>(null)
  const [shareCode, setShareCode] = useState('')
  const [form] = Form.useForm()

  // 分享码查看模式
  const [shareCodeParam, setShareCodeParam] = useState<string | null>(null)

  useEffect(() => {
    fetchData()
  }, [])

  const fetchData = async () => {
    if (!token) return
    setLoading(true)
    try {
      const headers = { Authorization: `Bearer ${token}` }
      const [notesRes, templatesRes] = await Promise.all([
        apiClient.get('/notes', { headers }),
        apiClient.get('/notes/templates', { headers }),
      ])
      setNotes(notesRes.data.notes || [])
      setTemplates(templatesRes.data || [])
    } catch (err: any) {
      message.error('加载笔记失败: ' + (err.message || '未知错误'))
    } finally {
      setLoading(false)
    }
  }

  const handleCreate = () => {
    setEditingNote(null)
    form.resetFields()
    setIsModalOpen(true)
  }

  const handleEdit = (note: Note) => {
    setEditingNote(note)
    form.setFieldsValue({
      template_type: note.template_type,
      title: note.title,
      ...note.content,
    })
    setIsModalOpen(true)
  }

  const handleView = (note: Note) => {
    setViewingNote(note)
    setIsViewModalOpen(true)
  }

  const handleDelete = async (noteId: string) => {
    if (!token) return
    try {
      const headers = { Authorization: `Bearer ${token}` }
      await apiClient.delete(`/notes/${noteId}`, { headers })
      message.success('删除成功')
      fetchData()
    } catch (err: any) {
      message.error('删除失败: ' + (err.message || '未知错误'))
    }
  }

  const handleShare = async (note: Note) => {
    if (!token) return
    try {
      const headers = { Authorization: `Bearer ${token}` }
      const res = await apiClient.post(`/notes/${note.id}/share`, {}, { headers })
      setShareCode(res.data.share_code || '')
      setIsShareModalOpen(true)
    } catch (err: any) {
      message.error('分享失败: ' + (err.message || '未知错误'))
    }
  }

  const handleSubmit = async () => {
    if (!token) return
    try {
      const values = await form.validateFields()
      const headers = { Authorization: `Bearer ${token}` }
      const content: NoteContent = {}
      const templateConfig = TEMPLATE_CONFIG[values.template_type]

      templateConfig.fields.forEach((field) => {
        if (values[field.key]) {
          content[field.key] = values[field.key]
        }
      })

      const payload = {
        template_type: values.template_type,
        title: values.title,
        content,
      }

      if (editingNote) {
        await apiClient.put(`/notes/${editingNote.id}`, payload, { headers })
        message.success('更新成功')
      } else {
        await apiClient.post('/notes', payload, { headers })
        message.success('创建成功')
      }

      setIsModalOpen(false)
      fetchData()
    } catch (err: any) {
      message.error('保存失败: ' + (err.message || '未知错误'))
    }
  }

  // 渲染笔记内容预览
  const renderNotePreview = (note: Note) => {
    const config = TEMPLATE_CONFIG[note.template_type]
    if (!config) return null

    return (
      <div style={{ padding: '8px 0' }}>
        {config.fields.map((field) => {
          const value = note.content?.[field.key]
          if (!value) return null
          return (
            <div key={field.key} style={{ marginBottom: 8 }}>
              <Text type="secondary" style={{ fontSize: 12 }}>{field.label}:</Text>
              <div style={{ background: '#f5f5f5', padding: 8, borderRadius: 4, marginTop: 4 }}>
                {value}
              </div>
            </div>
          )
        })}
      </div>
    )
  }

  // 渲染模板选择
  const renderTemplateSelector = () => (
    <Form.Item name="template_type" label="笔记模板" rules={[{ required: true }]}>
      <Select placeholder="选择笔记模板">
        {getTemplateList().map((t) => (
          <Select.Option key={t.type} value={t.type}>
            <Space>
              <Tag color={TEMPLATE_CONFIG[t.type]?.color}>{TEMPLATE_CONFIG[t.type]?.icon}</Tag>
              <span>{t.name}</span>
            </Space>
          </Select.Option>
        ))}
      </Select>
    </Form.Item>
  )

  // 渲染表单字段
  const renderFormFields = () => {
    const templateType = Form.useWatch('template_type', form)
    if (!templateType) return null

    const config = TEMPLATE_CONFIG[templateType]
    if (!config) return null

    return (
      <>
        {config.fields.map((field) => (
          <Form.Item
            key={field.key}
            name={field.key}
            label={field.label}
            rules={[{ required: field.key === 'notes' || field.key === 'cue' }]}
          >
            {field.key === 'summary' && templateType === 'draft' ? (
              <Input placeholder={field.placeholder} />
            ) : (
              <TextArea rows={3} placeholder={field.placeholder} />
            )}
          </Form.Item>
        ))}
      </>
    )
  }

  if (loading) {
    return (
      <Layout style={{ minHeight: '100vh' }}>
        <Header style={{ background: '#fff', display: 'flex', alignItems: 'center', padding: '0 24px' }}>
          <Title level={4} style={{ margin: 0 }}>我的笔记</Title>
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
          <BookOutlined style={{ fontSize: 24 }} />
          <Title level={4} style={{ margin: 0 }}>笔记工具</Title>
        </div>
        <Button type="primary" icon={<PlusOutlined />} onClick={handleCreate}>
          新建笔记
        </Button>
      </Header>

      <Content style={{ padding: 24 }}>
        {/* 模板选择栏 */}
        <Card size="small" style={{ marginBottom: 16 }}>
          <Space wrap>
            <Text strong>模板:</Text>
            {getTemplateList().map((t) => {
              const config = TEMPLATE_CONFIG[t.type]
              return (
                <Tag key={t.type} icon={config?.icon} color={config?.color} style={{ padding: '4px 12px' }}>
                  {t.name}
                </Tag>
              )
            })}
          </Space>
        </Card>

        {/* 笔记列表 */}
        {notes.length === 0 ? (
          <Empty description="暂无笔记" image={Empty.PRESENTED_IMAGE_SIMPLE}>
            <Button type="primary" onClick={handleCreate}>新建笔记</Button>
          </Empty>
        ) : (
          <List
            grid={{ gutter: 16, xs: 1, sm: 2, md: 3 }}
            dataSource={notes}
            renderItem={(note) => {
              const config = TEMPLATE_CONFIG[note.template_type]
              return (
                <List.Item>
                  <Card
                    title={note.title}
                    extra={
                      <Space>
                        <Button size="small" icon={<EditOutlined />} onClick={() => handleEdit(note)} />
                        <Button size="small" icon={<ShareAltOutlined />} onClick={() => handleShare(note)} />
                        <Popconfirm title="确认删除?" onConfirm={() => handleDelete(note.id)}>
                          <Button size="small" danger icon={<DeleteOutlined />} />
                        </Popconfirm>
                      </Space>
                    }
                    style={{ borderTop: `3px solid ${config?.color || '#1890ff'}` }}
                  >
                    <Space direction="vertical" style={{ width: '100%' }} size="small">
                      <Tag color={config?.color}>{config?.icon} {note.template_type}</Tag>
                      {renderNotePreview(note)}
                      <Text type="secondary" style={{ fontSize: 12 }}>
                        创建于: {new Date(note.created_at).toLocaleString('zh-CN')}
                      </Text>
                      {note.is_shared && <Tag color="green">已分享</Tag>}
                    </Space>
                  </Card>
                </List.Item>
              )
            }}
          />
        )}
      </Content>

      {/* 创建/编辑模态框 */}
      <Modal
        title={editingNote ? '编辑笔记' : '新建笔记'}
        open={isModalOpen}
        onOk={handleSubmit}
        onCancel={() => setIsModalOpen(false)}
        width={700}
      >
        <Form form={form} layout="vertical" initialValues={{ template_type: 'cornell' }}>
          {renderTemplateSelector()}
          <Form.Item name="title" label="标题" rules={[{ required: true, message: '请输入标题' }]}>
            <Input placeholder="输入笔记标题" />
          </Form.Item>
          {renderFormFields()}
        </Form>
      </Modal>

      {/* 查看笔记模态框 */}
      <Modal
        title={viewingNote?.title}
        open={isViewModalOpen}
        onCancel={() => setIsViewModalOpen(false)}
        footer={[
          <Button key="close" onClick={() => setIsViewModalOpen(false)}>关闭</Button>,
        ]}
        width={700}
      >
        {viewingNote && (
          <div>
            <Tag color={TEMPLATE_CONFIG[viewingNote.template_type]?.color}>
              {TEMPLATE_CONFIG[viewingNote.template_type]?.icon} {viewingNote.template_type}
            </Tag>
            {renderNotePreview(viewingNote)}
          </div>
        )}
      </Modal>

      {/* 分享模态框 */}
      <Modal
        title="分享笔记"
        open={isShareModalOpen}
        onCancel={() => setIsShareModalOpen(false)}
        footer={[
          <Button key="copy" type="primary" onClick={() => navigator.clipboard.writeText(shareCode)}>
            复制分享码
          </Button>,
          <Button key="close" onClick={() => setIsShareModalOpen(false)}>关闭</Button>,
        ]}
      >
        <div style={{ textAlign: 'center' }}>
          <Title level={3}>{shareCode}</Title>
          <Paragraph>复制此分享码，其他用户可在笔记页面输入查看</Paragraph>
        </div>
      </Modal>
    </Layout>
  )
}