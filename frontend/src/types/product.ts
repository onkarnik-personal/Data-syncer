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
