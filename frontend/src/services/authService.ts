import api, { handleApiError } from './api'
import { LoginRequest, LoginResponse, RegisterRequest, User } from '@/types'

export const authService = {
  async login(credentials: LoginRequest): Promise<LoginResponse> {
    try {
      const formData = new FormData()
      formData.append('username', credentials.username)
      formData.append('password', credentials.password)
      
      const response = await api.post<LoginResponse>('/api/auth/login', formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      })
      return response.data
    } catch (error) {
      handleApiError(error)
      throw error
    }
  },

  async register(userData: RegisterRequest): Promise<User> {
    try {
      const response = await api.post<User>('/api/auth/register', userData)
      return response.data
    } catch (error) {
      handleApiError(error)
      throw error
    }
  },

  async getCurrentUser(): Promise<User> {
    try {
      const response = await api.get<User>('/api/auth/me')
      return response.data
    } catch (error) {
      handleApiError(error)
      throw error
    }
  },

  async updateProfile(updates: Partial<User>): Promise<User> {
    try {
      const response = await api.patch<User>('/api/auth/me', updates)
      return response.data
    } catch (error) {
      handleApiError(error)
      throw error
    }
  },

  async changePassword(currentPassword: string, newPassword: string): Promise<void> {
    try {
      await api.post('/api/auth/change-password', {
        current_password: currentPassword,
        new_password: newPassword,
      })
    } catch (error) {
      handleApiError(error)
      throw error
    }
  },
}