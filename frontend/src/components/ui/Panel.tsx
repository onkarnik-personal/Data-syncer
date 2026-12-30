import type { ReactNode } from 'react'

type PanelProps = {
  title: string
  description: string
  children: ReactNode
}

export function Panel({ title, description, children }: PanelProps) {
  return (
    <section className="panel">
      <header className="panel__header">
        <h2>{title}</h2>
        <p>{description}</p>
      </header>
      {children}
    </section>
  )
}
