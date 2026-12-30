import type { DatabaseStatus } from '../../types/database'

type StatusBadgeProps = {
  children: string
  tone?: DatabaseStatus
}

export function StatusBadge({ children, tone = 'not-checked' }: StatusBadgeProps) {
  return <span className={`status-badge status-badge--${tone}`}>{children}</span>
}
