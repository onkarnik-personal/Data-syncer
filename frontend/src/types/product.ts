export type ProductPreview = {
  id: number
  title: string
  category: string
  price: number
  stock: number
  thumbnail: string
}

export type ProductResponse = {
  products: ProductPreview[]
  total: number
  skip: number
  limit: number
}

export type SyncResponse = {
  requested_count: number
  synced_count: number
  successful_batches: number
  failed_batches: number
  errors: string[]
}
