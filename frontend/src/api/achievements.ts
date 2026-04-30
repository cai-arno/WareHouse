import apiClient from './axios'

export interface AchievementItem {
  id: string
  name: string
  description: string
  icon: string
  criteria: string
  is_unlocked: boolean
  progress: number
  unlocked_at: string | null
}

export interface AchievementListResponse {
  total: number
  achievements: AchievementItem[]
}

export const getAchievements = () => {
  return apiClient.get('/achievements') as Promise<AchievementListResponse>
}

export const getAllAchievements = () => {
  return apiClient.get('/achievements/all')
}

export const unlockAchievement = (achievementId: string) => {
  return apiClient.post(`/achievements/${achievementId}/unlock`)
}