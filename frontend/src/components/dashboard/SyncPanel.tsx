import { Button } from '../ui/Button'
import { NumberField } from '../ui/NumberField'
import { Panel } from '../ui/Panel'

export function SyncPanel() {
  return (
    <Panel
      title="Sync products"
      description="Import a chosen number of products into PostgreSQL."
    >
      <div className="sync-controls">
        <NumberField label="Products to sync" defaultValue={40} />
        <Button>Start sync</Button>
      </div>
      <p className="sync-note">
        <strong>Batching is handled for you.</strong> The API processes up to 20
        products per batch and records each batch outcome.
      </p>
    </Panel>
  )
}
