import './App.css'
import { CatalogPreview } from './components/dashboard/CatalogPreview'
import { DatabasePanel } from './components/dashboard/DatabasePanel'
import { SyncPanel } from './components/dashboard/SyncPanel'
import { DashboardHeader } from './components/layout/DashboardHeader'
import { Sidebar } from './components/layout/Sidebar'
import { useDatabaseHealth } from './hooks/useDatabaseHealth'

function App() {
  const { status, checkDatabase } = useDatabaseHealth()

  return (
    <div className="app-shell">
      <Sidebar />

      <main className="main-content" id="overview">
        <DashboardHeader databaseStatus={status} onCheckDatabase={checkDatabase} />

        <div className="content">
          <div className="task-grid">
            <SyncPanel />
            <DatabasePanel status={status} onCheck={checkDatabase} />
          </div>
          <CatalogPreview />
        </div>
      </main>
    </div>
  )
}

export default App
