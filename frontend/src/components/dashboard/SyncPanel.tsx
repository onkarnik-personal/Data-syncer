import { useState } from 'react'
import { useSyncData } from '../../hooks/useSyncData'
import { Button } from '../ui/Button'
import { NumberField } from '../ui/NumberField'
import { Panel } from '../ui/Panel'

export function SyncPanel() {
  const [count, setCount] = useState<number>(10)
  const { syncData, status, result, error } = useSyncData(count)

  return (
    <Panel
      title="Sync products"
      description="Import a chosen number of products into PostgreSQL."
    >
      <div className="sync-controls">
        <NumberField label="Products to sync" min={0} value={count} onChange={e => setCount(Number(e.target.value))}/>
        <Button onClick={syncData} disabled={status === 'syncing'}>
          {status === 'syncing' ? 'Syncing…' : 'Start sync'}
        </Button>
      </div>
      <p className="sync-note">
        <strong>Batching is handled for you.</strong> The API processes up to 20
        products per batch and records each batch outcome.
      </p>
      {result && (
        <p className={`sync-result sync-result--${status}`} role="status">
          {status === 'partial' ? 'Sync finished with batch errors.' : 'Sync completed.'}{' '}
          Synced {result.synced_count} of {result.requested_count} requested products
          across {result.successful_batches + result.failed_batches} batches
          ({result.failed_batches} failed).
        </p>
      )}
      {error && <p className="sync-result sync-result--error" role="alert">{error}</p>}
    </Panel>
  )
}
