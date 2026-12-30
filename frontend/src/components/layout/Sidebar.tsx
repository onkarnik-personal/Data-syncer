export function Sidebar() {
  return (
    <aside className="sidebar">
      <div className="brand">
        <span className="brand__mark" aria-hidden="true" />
        Product sync
      </div>

      <p className="sidebar__label">Workspace</p>
      <nav className="navigation" aria-label="Main navigation">
        <a className="navigation__item navigation__item--active" href="#overview">
          Overview
        </a>
        <a className="navigation__item" href="#catalog">
          Catalog preview
        </a>
        <a className="navigation__item" href="#database">
          Database
        </a>
      </nav>

      <p className="sidebar__footer">FastAPI · PostgreSQL</p>
    </aside>
  )
}
