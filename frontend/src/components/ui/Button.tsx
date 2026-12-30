import type { ComponentPropsWithoutRef } from 'react'

type ButtonProps = ComponentPropsWithoutRef<'button'> & {
  quiet?: boolean
}

export function Button({ children, quiet = false, className, ...props }: ButtonProps) {
  const buttonClassName = quiet ? 'button button--quiet' : 'button'

  return (
    <button
      {...props}
      className={[buttonClassName, className].filter(Boolean).join(' ')}
      type={props.type ?? 'button'}
    >
      {children}
    </button>
  )
}
