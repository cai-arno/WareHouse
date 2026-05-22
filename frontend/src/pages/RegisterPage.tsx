import { useState } from 'react'
import { Form, Input, Button, Card, message, Typography, Select } from 'antd'
import { MobileOutlined, LockOutlined } from '@ant-design/icons'
import { Link, useNavigate } from 'react-router-dom'
import { useAuthStore } from '../stores/authStore'

const { Title, Text } = Typography

export default function RegisterPage() {
  const [loading, setLoading] = useState(false)
  const navigate = useNavigate()
  const { register } = useAuthStore()

  const onFinish = async (values: {
    phone: string
    password: string
    confirmPassword: string
    role: string
  }) => {
    if (values.password !== values.confirmPassword) {
      message.error('两次密码不一致')
      return
    }
    if (values.password.length < 6) {
      message.error('密码至少6位')
      return
    }

    setLoading(true)
    try {
      await register(values.phone, values.password, values.role)
      message.success('注册成功')
      navigate('/home')
    } catch (err: any) {
      const errMsg = err.response?.data?.detail || '注册失败，请稍后重试'
      message.error(errMsg)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div
      style={{
        minHeight: '100vh',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        background: 'linear-gradient(135deg, var(--color-primary) 0%, var(--color-primary-dark) 100%)',
        padding: '1rem',
      }}
    >
      <Card
        style={{
          width: '100%',
          maxWidth: 400,
          borderRadius: 'var(--radius-lg)',
          boxShadow: '0 20px 60px rgba(0,0,0,0.3)',
        }}
        styles={{ body: { padding: '2rem' } }}
      >
        <div style={{ textAlign: 'center', marginBottom: '2rem' }}>
          <Title level={2} style={{ marginBottom: '0.5rem', color: 'var(--color-primary)' }}>
            伴学网
          </Title>
          <Text type="secondary">创建账号，开始学习之旅</Text>
        </div>

        <Form
          name="register"
          onFinish={onFinish}
          layout="vertical"
          size="large"
          requiredMark={false}
        >
          <Form.Item
            name="phone"
            validateTrigger="onBlur"
            rules={[
              { required: true, message: '请输入手机号' },
              { pattern: /^1[3-9]\d{9}$/, message: '手机号格式不正确（11位数字）' },
            ]}
          >
            <Input
              prefix={<MobileOutlined style={{ color: '#bfbfbf' }} />}
              placeholder="手机号"
              maxLength={11}
            />
          </Form.Item>

          <Form.Item
            name="password"
            validateTrigger="onBlur"
            rules={[
              { required: true, message: '请输入密码' },
              { min: 6, message: '密码至少6位' },
            ]}
          >
            <Input.Password
              prefix={<LockOutlined style={{ color: '#bfbfbf' }} />}
              placeholder="密码（至少6位）"
            />
          </Form.Item>

          <Form.Item
            name="confirmPassword"
            validateTrigger="onBlur"
            rules={[
              { required: true, message: '请确认密码' },
              ({ getFieldValue }) => ({
                validator(_, value) {
                  if (!value || getFieldValue('password') === value) {
                    return Promise.resolve()
                  }
                  return Promise.reject(new Error('两次密码不一致'))
                },
              }),
            ]}
          >
            <Input.Password
              prefix={<LockOutlined style={{ color: '#bfbfbf' }} />}
              placeholder="确认密码"
            />
          </Form.Item>

          <Form.Item
            name="role"
            rules={[{ required: true, message: '请选择角色' }]}
            initialValue="student"
          >
            <Select
              size="large"
              placeholder="选择角色"
              style={{ borderRadius: 'var(--radius-md)' }}
              options={[
                { value: 'student', label: '我是学生' },
                { value: 'parent', label: '我是家长' },
              ]}
            />
          </Form.Item>

          <Form.Item style={{ marginBottom: '1rem' }}>
            <Button
              type="primary"
              htmlType="submit"
              loading={loading}
              block
              style={{
                height: 48,
                fontSize: '1rem',
                borderRadius: 'var(--radius-md)',
                background: 'linear-gradient(135deg, var(--color-primary) 0%, var(--color-primary-dark) 100%)',
                border: 'none',
              }}
            >
              注册
            </Button>
          </Form.Item>
        </Form>

        <div style={{ textAlign: 'center', marginTop: '1rem' }}>
          <Text type="secondary">
            已有账号？{' '}
            <Link
              to="/login"
              style={{ color: 'var(--color-primary)', fontWeight: 600 }}
            >
              去登录
            </Link>
          </Text>
        </div>
      </Card>
    </div>
  )
}
