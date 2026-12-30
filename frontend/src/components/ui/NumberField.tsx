type NumberFieldProps = {
  label: string
  defaultValue: number
  min?: number
}

export function NumberField({ label, defaultValue, min = 0 }: NumberFieldProps) {
  return (
    <label className="number-field">
      <span>{label}</span>
      <input type="number" min={min} defaultValue={defaultValue} />
    </label>
  )
}
