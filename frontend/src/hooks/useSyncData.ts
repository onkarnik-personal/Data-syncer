import { useState } from 'react'
import type { SyncResponse } from '../types/product'

const API_URL = import.meta.env.VITE_API_URL

export function useSyncData(count: number) {
  const [status, setStatus] = useState<'idle' | 'syncing' | 'success' | 'partial' | 'error'>('idle')
  const [result, setResult] = useState<SyncResponse | null>(null)
  const [error, setError] = useState<string | null>(null)

  const syncData = async () => {
    setStatus('syncing')
    setResult(null)
    setError(null)

    try {
      const response = await fetch(`${API_URL}/sync?count=${encodeURIComponent(count)}`, {
        method: 'POST',
      })
      if (!response.ok) {
        throw new Error(`Sync failed: ${response.status}`)
      }

      const data: SyncResponse = await response.json()
      setResult(data)
      setStatus(data.failed_batches > 0 ? 'partial' : 'success')
    } catch (error) {
      setError(error instanceof Error ? error.message : 'Sync failed')
      setStatus('error')
    }
  }

  return { syncData, status, result, error }
}
