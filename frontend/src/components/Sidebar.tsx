import { NavLink } from 'react-router-dom'
import {
  ShieldCheck,
  LayoutDashboard,
  GitBranch,
  Code2,
  Bug,
  ShieldAlert,
  FlaskConical,
  Workflow,
  Terminal,
  FileText,
  Bot,
  History,
  Settings
} from 'lucide-react'

const navigation = [
  { name: 'Overview', path: '/', icon: LayoutDashboard },
  { name: 'Repositories', path: '/repositories', icon: GitBranch },
  { name: 'Code Review', path: '/review', icon: Code2 },
  { name: 'Bug Detection', path: '/bugs', icon: Bug },
  { name: 'Security Scanner', path: '/security', icon: ShieldAlert },
  { name: 'Test Generator', path: '/tests', icon: FlaskConical },
  { name: 'CI/CD Pipelines', path: '/pipelines', icon: Workflow },
  { name: 'Deployment Analyzer', path: '/deployment', icon: Terminal },
  { name: 'Documentation', path: '/documentation', icon: FileText },
  { name: 'Developer Assistant', path: '/assistant', icon: Bot },
  { name: 'Review History', path: '/history', icon: History },
  { name: 'Settings', path: '/settings', icon: Settings }
]

export default function Sidebar() {
  return (
    <aside className="sidebar">
      <div className="brand">
        <div className="brand-icon">
          <ShieldCheck size={28} />
        </div>

        <div>
          <h2>DevSentinel AI</h2>
          <span>Developer Intelligence</span>
        </div>
      </div>

      <p className="nav-label">WORKSPACE</p>

      <nav>
        {navigation.map(({ name, path, icon: Icon }) => (
          <NavLink
            key={path}
            to={path}
            end={path === '/'}
            className={({ isActive }) =>
              `nav-item ${isActive ? 'active' : ''}`
            }
          >
            <Icon size={19} />
            <span>{name}</span>
          </NavLink>
        ))}
      </nav>

      <div className="sidebar-footer">
        <span className="status-dot" />
        DevSentinel AI v1.0
      </div>
    </aside>
  )
}
