import type { Dispatch, SetStateAction } from 'react'
import type { ProductResponse } from '../types/product'

const API_URL = import.meta.env.VITE_API_URL

export function useGetData(
  setData: Dispatch<SetStateAction<ProductResponse | null>>,
  skip = 0,
  limit = 10,
) {
    const getData = async () => {
        const endpoint = `${API_URL}/data?skip=${skip}&limit=${limit}`
        const response = await fetch(endpoint)
        
        if (!response.ok) throw new Error(`Request failed: ${response.status}`)

        const data: ProductResponse = await response.json()

        setData(data)
    }

    return { getData }
}
