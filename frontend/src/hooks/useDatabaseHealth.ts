import { useState } from 'react'
import type { DatabaseStatus } from '../types/database'

const API_URL = import.meta.env.VITE_DEV_API_URL

type HealthResponse = {
  database?: string
}

export function useDatabaseHealth() {
  const [status, setStatus] = useState<DatabaseStatus>('not-checked')

  const checkDatabase = async () => {
    setStatus('checking')

    try {
      const response = await fetch(`${API_URL}/health/db`)
      if (!response.ok) {
        throw new Error(`Request failed: ${response.status}`)
      }

      const data: HealthResponse = await response.json()
      setStatus(data.database === 'connected' ? 'connected' : 'disconnected')
    } catch {
      setStatus('disconnected')
    }
  }

  return { status, checkDatabase }
}
