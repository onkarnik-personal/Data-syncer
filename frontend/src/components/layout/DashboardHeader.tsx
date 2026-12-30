import { Button } from '../ui/Button'
import { StatusBadge } from '../ui/StatusBadge'
import type { DatabaseStatus } from '../../types/database'

type DashboardHeaderProps = {
  databaseStatus: DatabaseStatus
  onCheckDatabase: () => void
}

const statusLabel: Record<DatabaseStatus, string> = {
  'not-checked': 'Not checked',
  checking: 'Checking',
  connected: 'Connected',
  disconnected: 'Unavailable',
}

export function DashboardHeader({ databaseStatus, onCheckDatabase }: DashboardHeaderProps) {

  return (
    <>
      <div className="topbar">
        <p className="breadcrumb">Workspace / Overview</p>
        <div className="topbar__status">
          <span>Database</span>
          <StatusBadge tone={databaseStatus}>{statusLabel[databaseStatus]}</StatusBadge>
        </div>
      </div>

      <header className="page-heading">
        <div>
          <p className="eyebrow">Catalog operations</p>
          <h1>Product sync</h1>
          <p className="page-heading__description">
            Preview the feed and bring products into your database.
          </p>
        </div>
        <Button quiet onClick={onCheckDatabase} disabled={databaseStatus === 'checking'}>
          {databaseStatus === 'checking' ? 'Checking…' : 'Check database'}
        </Button>
      </header>
    </>
  )
}
