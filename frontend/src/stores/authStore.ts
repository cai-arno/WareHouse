import { create } from 'zustand'
import { login as apiLogin, register as apiRegister, getMe, UserInfo } from '../api/auth'

interface AuthState {
  token: string | null
  user: UserInfo | null
  isAuthenticated: boolean
  login: (phone: string, password: string) => Promise<void>
  register: (phone: string, password: string, role: string) => Promise<void>
  logout: () => void
  checkAuth: () => boolean
}

export const useAuthStore = create<AuthState>((set) => ({
  token: localStorage.getItem('access_token'),
  user: JSON.parse(localStorage.getItem('user_info') || 'null'),
  isAuthenticated: !!localStorage.getItem('access_token'),

  login: async (phone: string, password: string) => {
    const res = await apiLogin({ phone, password })
    const { access_token, user_id, role } = res
    localStorage.setItem('access_token', access_token)

    // 登录后立即获取完整用户信息
    try {
      const me = await getMe()
      localStorage.setItem('user_info', JSON.stringify(me))
      set({ token: access_token, user: me, isAuthenticated: true })
    } catch {
      // 如果获取用户信息失败，用基本信息
      const basicUser: UserInfo = { id: user_id, phone, role, nickname: `用户${phone.slice(-4)}`, avatar_url: '' }
      localStorage.setItem('user_info', JSON.stringify(basicUser))
      set({ token: access_token, user: basicUser, isAuthenticated: true })
    }
  },

  register: async (phone: string, password: string, role: string) => {
    const res = await apiRegister({ phone, password, role })
    const { access_token, user_id } = res
    localStorage.setItem('access_token', access_token)

    // 注册后立即获取完整用户信息
    try {
      const me = await getMe()
      localStorage.setItem('user_info', JSON.stringify(me))
      set({ token: access_token, user: me, isAuthenticated: true })
    } catch {
      const basicUser: UserInfo = { id: user_id, phone, role, nickname: `用户${phone.slice(-4)}`, avatar_url: '' }
      localStorage.setItem('user_info', JSON.stringify(basicUser))
      set({ token: access_token, user: basicUser, isAuthenticated: true })
    }
  },

  logout: () => {
    localStorage.removeItem('access_token')
    localStorage.removeItem('user_info')
    set({ token: null, user: null, isAuthenticated: false })
    window.location.href = '/login'
  },

  checkAuth: () => {
    const token = localStorage.getItem('access_token')
    const userStr = localStorage.getItem('user_info')
    if (token && userStr) {
      try {
        const user = JSON.parse(userStr)
        set({ token, user, isAuthenticated: true })
        return true
      } catch {
        return false
      }
    }
    return false
  },
}))
