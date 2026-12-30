import { Button } from '../ui/Button'
import { NumberField } from '../ui/NumberField'
import { Panel } from '../ui/Panel'

export function CatalogPreview() {

  const handleLoadPreview = () => {}

  return (
    <div id="catalog">
      <Panel
        title="Catalog preview"
        description="Inspect a slice of the upstream product feed before syncing."
      >
        <div className="preview-controls">
          <NumberField label="Skip" defaultValue={0} />
          <NumberField label="Limit" defaultValue={10} />
          <div className="preview-controls__action">
            <Button onClick={handleLoadPreview}>Load preview</Button>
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
            <tr>
              <td colSpan={4}>
                <div className="empty-state">
                  <span className="empty-state__mark" aria-hidden="true" />
                  <strong>Preview is ready when you are</strong>
                  <p>Load products to inspect titles, categories, price, and stock.</p>
                </div>
              </td>
            </tr>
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
