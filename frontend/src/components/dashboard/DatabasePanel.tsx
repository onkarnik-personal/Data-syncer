import { Button } from '../ui/Button'
import { Panel } from '../ui/Panel'
import { StatusBadge } from '../ui/StatusBadge'
import type { DatabaseStatus } from '../../types/database'

type DatabasePanelProps = {
  status: DatabaseStatus
  onCheck: () => void
}

const statusLabel: Record<DatabaseStatus, string> = {
  'not-checked': 'Not checked',
  checking: 'Checking',
  connected: 'Connected',
  disconnected: 'Unavailable',
}

const statusMessage: Record<DatabaseStatus, string> = {
  'not-checked': 'Run a check to see the current state.',
  checking: 'Checking the database connection…',
  connected: 'The app can reach PostgreSQL.',
  disconnected: 'Could not confirm a database connection.',
}

export function DatabasePanel({ status, onCheck }: DatabasePanelProps) {
  return (
    <Panel
      title="Database health"
      description="Confirm the app can reach PostgreSQL."
    >
      <div className="health-row" id="database">
        <div>
          <p className="health-row__title">Connection</p>
          <p className="health-row__caption">{statusMessage[status]}</p>
        </div>
        <StatusBadge tone={status}>{statusLabel[status]}</StatusBadge>
      </div>
      <p className="health-detail">
        Endpoint <code>GET /health/db</code>
      </p>
      <div className="health-action">
        <Button quiet onClick={onCheck} disabled={status === 'checking'}>
          {status === 'checking' ? 'Checking…' : 'Check connection'}
        </Button>
      </div>
    </Panel>
  )
}
