import { Layout, Button, Typography, Space } from 'antd'
import { ArrowLeftOutlined } from '@ant-design/icons'
import { useNavigate } from 'react-router-dom'

const { Header } = Layout
const { Title, Text } = Typography

interface CommonHeaderProps {
  title: string
  titleColor?: string
  showBack?: boolean
  onBack?: () => void
  backPath?: string
  rightContent?: React.ReactNode
  rightText?: string
  icon?: React.ReactNode
}

export default function CommonHeader({
  title,
  titleColor = '#4F46E5',
  showBack = false,
  onBack,
  backPath,
  rightContent,
  rightText,
  icon,
}: CommonHeaderProps) {
  const navigate = useNavigate()

  const handleBack = () => {
    if (onBack) {
      onBack()
    } else if (backPath) {
      navigate(backPath)
    } else {
      navigate(-1)
    }
  }

  return (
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
      <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
        {showBack && (
          <Button type="text" icon={<ArrowLeftOutlined />} onClick={handleBack} style={{ color: '#64748B' }}>
            返回
          </Button>
        )}
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
          {icon && <span style={{ fontSize: '1.5rem' }}>{icon}</span>}
          <Title level={4} style={{ margin: 0, color: titleColor }}>{title}</Title>
        </div>
      </div>
      <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
        {rightContent}
        {rightText && (
          <Text type="secondary" style={{ fontSize: '0.9rem' }}>{rightText}</Text>
        )}
      </div>
    </Header>
  )
}