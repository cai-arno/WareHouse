import { createBrowserRouter, Navigate } from 'react-router-dom'
import LoginPage from '../pages/LoginPage'
import RegisterPage from '../pages/RegisterPage'
import HomePage from '../pages/HomePage'
import SelectTypePage from '../pages/SelectTypePage'
import PracticePage from '../pages/PracticePage'
import WrongAnswersPage from '../pages/WrongAnswersPage'
import AchievementsPage from '../pages/AchievementsPage'
import PetsPage from '../pages/PetsPage'
import ParentHomePage from '../pages/ParentHomePage'
import LearningReportPage from '../pages/LearningReportPage'
import DiagnosisPage from '../pages/DiagnosisPage'
import NotesPage from '../pages/NotesPage'
import { useAuthStore } from '../stores/authStore'

// 受保护的路由组件
function ProtectedRoute({ children }: { children: React.ReactNode }) {
  const isAuthenticated = useAuthStore((state) => state.isAuthenticated)

  if (!isAuthenticated) {
    return <Navigate to="/login" replace />
  }

  return <>{children}</>
}

// 公共路由（已登录则跳转到首页）
function PublicRoute({ children }: { children: React.ReactNode }) {
  const isAuthenticated = useAuthStore((state) => state.isAuthenticated)

  if (isAuthenticated) {
    return <Navigate to="/home" replace />
  }

  return <>{children}</>
}

const router = createBrowserRouter([
  {
    path: '/',
    element: <Navigate to="/home" replace />,
  },
  {
    path: '/login',
    element: (
      <PublicRoute>
        <LoginPage />
      </PublicRoute>
    ),
  },
  {
    path: '/register',
    element: (
      <PublicRoute>
        <RegisterPage />
      </PublicRoute>
    ),
  },
  {
    path: '/home',
    element: (
      <ProtectedRoute>
        <HomePage />
      </ProtectedRoute>
    ),
  },
  {
    path: '/select-type',
    element: (
      <ProtectedRoute>
        <SelectTypePage />
      </ProtectedRoute>
    ),
  },
  {
    path: '/practice',
    element: (
      <ProtectedRoute>
        <PracticePage />
      </ProtectedRoute>
    ),
  },
  {
    path: '/wrong-answers',
    element: (
      <ProtectedRoute>
        <WrongAnswersPage />
      </ProtectedRoute>
    ),
  },
  {
    path: '/achievements',
    element: (
      <ProtectedRoute>
        <AchievementsPage />
      </ProtectedRoute>
    ),
  },
  {
    path: '/pets',
    element: (
      <ProtectedRoute>
        <PetsPage />
      </ProtectedRoute>
    ),
  },
  {
    path: '/parent',
    element: (
      <ProtectedRoute>
        <ParentHomePage />
      </ProtectedRoute>
    ),
  },
  {
    path: '/parent/report',
    element: (
      <ProtectedRoute>
        <LearningReportPage />
      </ProtectedRoute>
    ),
  },
  {
    path: '/diagnosis',
    element: (
      <ProtectedRoute>
        <DiagnosisPage />
      </ProtectedRoute>
    ),
  },
  {
    path: '/notes',
    element: (
      <ProtectedRoute>
        <NotesPage />
      </ProtectedRoute>
    ),
  },
  {
    path: '*',
    element: <Navigate to="/home" replace />,
  },
])

export default router
