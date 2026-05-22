import { useState, useEffect } from 'react'
import { Layout, Card, Typography, Button, Progress, Space, message, Spin, Modal } from 'antd'
import { Tag } from 'antd'
import { useNavigate } from 'react-router-dom'
import { HeartOutlined, StarOutlined, ThunderboltOutlined } from '@ant-design/icons'
import { getPets, createPet, feedPet } from '../api/pets'
import type { PetItem } from '../api/pets'

const { Header, Content } = Layout
const { Title, Text } = Typography

const petTypeEmojis: Record<string, string> = {
  cat: '🐱',
  mouse: '🐭',
  bear: '🐻',
}

const petTypeNames: Record<string, string> = {
  cat: '学霸猫',
  mouse: '勤学鼠',
  bear: '智慧熊',
}

const petTypeDescriptions: Record<string, string> = {
  cat: '聪明伶俐，学习能力超强',
  mouse: '勤奋好问，永不言弃',
  bear: '稳重踏实，厚积薄发',
}

export default function PetsPage() {
  const [pets, setPets] = useState<PetItem[]>([])
  const [loading, setLoading] = useState(true)
  const [feeding, setFeeding] = useState(false)
  const [showCreateModal, setShowCreateModal] = useState(false)
  const navigate = useNavigate()

  useEffect(() => {
    fetchPets()
  }, [])

  const fetchPets = async () => {
    try {
      const res = await getPets()
      setPets(res.pets || [])
    } catch (err) {
      message.error('加载宠物失败')
    } finally {
      setLoading(false)
    }
  }

  const handleCreatePet = async (petType: string) => {
    try {
      const newPet = await createPet(petType)
      setPets([newPet])
      setShowCreateModal(false)
      message.success(`${petTypeNames[petType]}加入成功！`)
    } catch (err: any) {
      message.error(err?.response?.data?.detail || '创建宠物失败')
    }
  }

  const handleFeed = async (petId: string) => {
    setFeeding(true)
    try {
      const res = await feedPet(petId)
      setPets(pets.map((p) =>
        p.id === petId
          ? { ...p, hunger: res.hunger, mood: res.mood, experience: res.experience, level: res.level }
          : p
      ))
      message.success(res.message)
    } catch (err) {
      message.error('喂养失败')
    } finally {
      setFeeding(false)
    }
  }

  const getMoodIcon = (mood: number) => {
    if (mood >= 80) return '😄'
    if (mood >= 60) return '😊'
    if (mood >= 40) return '😐'
    if (mood >= 20) return '😢'
    return '😭'
  }

  const getHungerColor = (hunger: number) => {
    if (hunger >= 60) return '#10B981'
    if (hunger >= 30) return '#F59E0B'
    return 'var(--color-danger)'
  }

  if (loading) {
    return (
      <Layout style={{ minHeight: '100vh', background: '#f0f2f5' }}>
        <Header style={{ background: 'white', padding: '0 1.5rem', boxShadow: '0 2px 8px rgba(0,0,0,0.06)' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
            <Button type="text" onClick={() => navigate('/home')} style={{ color: '#64748B' }}>
              ← 返回
            </Button>
            <Title level={4} style={{ margin: 0 }}>我的宠物</Title>
          </div>
        </Header>
        <Content style={{ maxWidth: 800, margin: '0 auto', padding: '1.5rem' }}>
          <div style={{ textAlign: 'center', padding: '3rem' }}>
            <Spin size="large" />
          </div>
        </Content>
      </Layout>
    )
  }

  if (pets.length === 0) {
    return (
      <Layout style={{ minHeight: '100vh', background: '#f0f2f5' }}>
        <Header style={{ background: 'white', display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: '0 1.5rem', boxShadow: '0 2px 8px rgba(0,0,0,0.06)', position: 'sticky', top: 0, zIndex: 100 }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
            <Button type="text" onClick={() => navigate('/home')} style={{ color: '#64748B' }}>
              ← 返回
            </Button>
            <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
              <span style={{ fontSize: '1.5rem' }}>🐾</span>
              <Title level={4} style={{ margin: 0, color: 'var(--color-info)' }}>我的宠物</Title>
            </div>
          </div>
        </Header>

        <Content style={{ maxWidth: 800, margin: '0 auto', padding: '1.5rem 1rem' }}>
          <Card style={{ borderRadius: 'var(--radius-lg)', textAlign: 'center' }} styles={{ body: { padding: '3rem 2rem' } }}>
            <div style={{ fontSize: '4rem', marginBottom: '1rem' }}>🐾</div>
            <Title level={4} style={{ color: '#64748B', margin: '0 0 0.5rem 0' }}>还没有宠物</Title>
            <Text type="secondary" style={{ fontSize: '0.95rem' }}>
              领养一只可爱的宠物，陪伴你一起学习成长吧！
            </Text>
            <div style={{ marginTop: '2rem' }}>
              <Space size="large">
                <Button type="primary" size="large" onClick={() => setShowCreateModal(true)} style={{ background: 'var(--color-info)', borderRadius: 'var(--radius-sm)' }}>
                  领养宠物
                </Button>
                <Button size="large" onClick={() => navigate('/home')} style={{ borderRadius: 'var(--radius-sm)' }}>
                  返回首页
                </Button>
              </Space>
            </div>
          </Card>

          <Modal
            title="选择你的宠物伙伴"
            open={showCreateModal}
            onCancel={() => setShowCreateModal(false)}
            footer={null}
            centered
          >
            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: '1rem', padding: '1rem 0' }}>
              {(['cat', 'mouse', 'bear'] as const).map((type) => (
                <Card
                  key={type}
                  hoverable
                  onClick={() => handleCreatePet(type)}
                  style={{ textAlign: 'center', borderRadius: 'var(--radius-md)' }}
                  styles={{ body: { padding: '1.5rem 1rem' } }}
                >
                  <div style={{ fontSize: '3rem', marginBottom: '0.75rem' }}>{petTypeEmojis[type]}</div>
                  <Text strong style={{ display: 'block', marginBottom: '0.5rem' }}>{petTypeNames[type]}</Text>
                  <Text type="secondary" style={{ fontSize: '0.8rem' }}>{petTypeDescriptions[type]}</Text>
                </Card>
              ))}
            </div>
          </Modal>
        </Content>
      </Layout>
    )
  }

  const pet = pets[0]

  return (
    <Layout style={{ minHeight: '100vh', background: '#f0f2f5' }}>
      <Header style={{ background: 'white', display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: '0 1.5rem', boxShadow: '0 2px 8px rgba(0,0,0,0.06)', position: 'sticky', top: 0, zIndex: 100 }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
          <Button type="text" onClick={() => navigate('/home')} style={{ color: '#64748B' }}>
            ← 返回
          </Button>
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
            <span style={{ fontSize: '1.5rem' }}>🐾</span>
            <Title level={4} style={{ margin: 0, color: 'var(--color-info)' }}>我的宠物</Title>
          </div>
        </div>
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
          <StarOutlined style={{ color: '#F59E0B' }} />
          <Text type="secondary" style={{ fontSize: '0.9rem' }}>Lv.{pet.level}</Text>
        </div>
      </Header>

      <Content style={{ maxWidth: 800, margin: '0 auto', padding: '1.5rem 1rem' }}>
        <Card
          style={{
            borderRadius: 'var(--radius-lg)',
            background: 'linear-gradient(135deg, #FEF3C7 0%, #FDE68A 100%)',
            border: '2px solid #F59E0B',
          }}
          styles={{ body: { padding: '2rem' } }}
        >
          <div style={{ display: 'flex', alignItems: 'center', gap: '2rem' }}>
            <div style={{
              width: 100,
              height: 100,
              borderRadius: '50%',
              background: 'white',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              fontSize: '4rem',
              boxShadow: '0 4px 12px rgba(0,0,0,0.15)',
            }}>
              {petTypeEmojis[pet.pet_type] || '🐾'}
            </div>
            <div style={{ flex: 1 }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem', marginBottom: '0.5rem' }}>
                <Title level={3} style={{ margin: 0 }}>{pet.name}</Title>
                <Tag color="gold">Lv.{pet.level}</Tag>
              </div>
              <Text type="secondary">{petTypeNames[pet.pet_type]} - {petTypeDescriptions[pet.pet_type]}</Text>
            </div>
            <div style={{ fontSize: '2.5rem' }}>
              {getMoodIcon(pet.mood)}
            </div>
          </div>
        </Card>

        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(2, 1fr)', gap: '1rem', marginTop: '1.5rem' }}>
          <Card style={{ borderRadius: 'var(--radius-lg)' }} styles={{ body: { padding: '1.5rem' } }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem', marginBottom: '1rem' }}>
              <span style={{ fontSize: '1.5rem' }}>🍖</span>
              <Text strong>饱食度</Text>
            </div>
            <Progress
              percent={pet.hunger}
              strokeColor={getHungerColor(pet.hunger)}
              format={(p) => <span style={{ fontWeight: 600 }}>{p}%</span>}
            />
            <Text type="secondary" style={{ fontSize: '0.8rem' }}>
              {pet.hunger < 30 ? '饿了，快喂食！' : pet.hunger < 60 ? '需要补充能量' : '吃饱喝足'}
            </Text>
          </Card>

          <Card style={{ borderRadius: 'var(--radius-lg)' }} styles={{ body: { padding: '1.5rem' } }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem', marginBottom: '1rem' }}>
              <span style={{ fontSize: '1.5rem' }}>😊</span>
              <Text strong>心情</Text>
            </div>
            <Progress
              percent={pet.mood}
              strokeColor={pet.mood >= 60 ? '#10B981' : '#F59E0B'}
              format={(p) => <span style={{ fontWeight: 600 }}>{p}%</span>}
            />
            <Text type="secondary" style={{ fontSize: '0.8rem' }}>
              {pet.mood >= 80 ? '非常开心' : pet.mood >= 60 ? '心情不错' : pet.mood >= 40 ? '有点低落' : '需要陪伴'}
            </Text>
          </Card>
        </div>

        <Card style={{ borderRadius: 'var(--radius-lg)', marginTop: '1rem' }} styles={{ body: { padding: '1.5rem' } }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem', marginBottom: '1rem' }}>
            <ThunderboltOutlined style={{ color: '#8B5CF6' }} />
            <Text strong>经验值</Text>
          </div>
          <Progress
            percent={Math.min(100, (pet.experience % 100))}
            strokeColor="#8B5CF6"
            format={() => `${pet.experience} / 100`}
          />
          <Text type="secondary" style={{ fontSize: '0.8rem' }}>
            距离下一级还需 {100 - (pet.experience % 100)} 经验
          </Text>
        </Card>

        <div style={{ marginTop: '1.5rem', textAlign: 'center' }}>
          <Button
            type="primary"
            size="large"
            icon={<HeartOutlined />}
            loading={feeding}
            onClick={() => handleFeed(pet.id)}
            style={{ background: 'var(--color-danger)', borderRadius: 'var(--radius-sm)', height: 48, fontSize: '1rem', minWidth: 200 }}
          >
            喂养宠物 (-5 积分)
          </Button>
        </div>
      </Content>
    </Layout>
  )
}