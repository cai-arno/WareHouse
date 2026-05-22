import apiClient from './axios'

// 登录请求/响应
export interface LoginData {
  phone: string
  password: string
}

export interface AuthResponse {
  access_token: string
  token_type: string
  user_id: string
  role: string
}

export interface UserInfo {
  id: string
  phone: string
  role: string
  nickname: string
  avatar_url: string
}

export const login = (data: LoginData) => {
  return apiClient.post('/auth/login', data) as Promise<AuthResponse>
}

export const register = (data: { phone: string; password: string; role: string }) => {
  return apiClient.post('/auth/register', {
    phone: data.phone,
    password: data.password,
    passwordConfirm: data.password,
    role: data.role,
  }) as Promise<AuthResponse>
}

export const getMe = () => {
  return apiClient.get('/auth/me') as Promise<UserInfo>
}

export const getChapters = () => {
  return apiClient.get('/questions/chapters/list')
}

export const getQuestions = (chapterId: string, pageSize = 20, questionType?: string) => {
  let url = `/questions?chapter_id=${chapterId}&page_size=${pageSize}`
  if (questionType) {
    url += `&question_type=${questionType}`
  }
  return apiClient.get(url)
}
