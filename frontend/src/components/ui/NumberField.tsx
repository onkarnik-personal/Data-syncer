import type { ComponentPropsWithoutRef } from 'react'

type NumberFieldProps = Omit<ComponentPropsWithoutRef<'input'>, 'type'> & {
  label: string
}

export function NumberField({ label, min = 0, ...inputProps }: NumberFieldProps) {
  return (
    <label className="number-field">
      <span>{label}</span>
      <input {...inputProps} type="number" min={min} />
    </label>
  )
}
