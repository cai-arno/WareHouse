import apiClient from './axios'

export interface PetItem {
  id: string
  name: string
  pet_type: string
  hunger: number
  mood: number
  experience: number
  level: number
  created_at: string
}

export interface PetListResponse {
  total: number
  pets: PetItem[]
}

export interface PetFeedResponse {
  pet_id: string
  hunger: number
  mood: number
  experience: number
  level: number
  message: string
}

export const getPets = () => {
  return apiClient.get('/pets') as Promise<PetListResponse>
}

export const createPet = (petType: string = 'cat') => {
  return apiClient.post('/pets', null, { params: { pet_type: petType } }) as Promise<PetItem>
}

export const getPetStatus = (petId: string) => {
  return apiClient.get(`/pets/${petId}/status`) as Promise<PetItem>
}

export const feedPet = (petId: string) => {
  return apiClient.post('/pets/feed', { pet_id: petId }) as Promise<PetFeedResponse>
}