import { useState } from 'react'
import { Button } from '../ui/Button'
import { NumberField } from '../ui/NumberField'
import { Panel } from '../ui/Panel'
import { useGetData } from '../../hooks/useGetData'
import type { ProductResponse } from '../../types/product'

export function CatalogPreview() {
  const [skip, setSkip] = useState(0)
  const [limit, setLimit] = useState(10)
  const [data, setData] = useState<ProductResponse | null>(null)
  
  const { getData } = useGetData(setData, skip, limit)

  return (
    <div id="catalog">
      <Panel
        title="Catalog preview"
        description="Inspect a slice of the upstream product feed before syncing."
      >
        <div className="preview-controls">
          <NumberField label="Skip" min={0} value={skip} onChange={e => setSkip(Number(e.target.value))} />
          <NumberField label="Limit" min={1} value={limit} onChange={e => setLimit(Number(e.target.value))} />
          <div className="preview-controls__action">
            <Button onClick={getData}>Load preview</Button>
          </div>
        </div>

        <table className="preview-table">
          <thead>
            <tr>
              <th scope="col">Product</th>
              <th scope="col">Category</th>
              <th scope="col">Price</th>
              <th scope="col">Stock</th>
            </tr>
          </thead>
          <tbody>
            {data?.products.map(product => (
              <tr key={product.id}>
                <td>
                  <div className="product-cell">
                    <img src={product.thumbnail} alt="" />
                    <span>{product.title}</span>
                  </div>
                </td>
                <td>{product.category}</td>
                <td>{new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD' }).format(product.price)}</td>
                <td>{product.stock}</td>
              </tr>
            ))}
            {(!data || data.products.length === 0) && (
              <tr>
                <td colSpan={4}>
                  <div className="empty-state">
                    <span className="empty-state__mark" aria-hidden="true" />
                    <strong>{data ? 'No products found' : 'Preview is ready when you are'}</strong>
                    <p>{data ? 'Try a different skip value.' : 'Load products to inspect titles, categories, price, and stock.'}</p>
                  </div>
                </td>
              </tr>
            )}
          </tbody>
        </table>

        <div className="preview-footer">
          <span>Source feed · DummyJSON</span>
          <span>GET <code>/data</code></span>
        </div>
      </Panel>
    </div>
  )
}
