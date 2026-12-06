import {
  GitBranch,
  Code2,
  Bug,
  ShieldAlert,
  ArrowUpRight,
  Workflow,
  Terminal,
  FileText
} from 'lucide-react'

import { Link } from 'react-router-dom'
import StatCard from '../components/StatCard'

export default function Dashboard() {
  const actions = [
    {
      title: 'Review Source Code',
      description: 'Analyze code quality and identify issues.',
      icon: Code2,
      path: '/review'
    },
    {
      title: 'Scan Security Risks',
      description: 'Identify potentially insecure code patterns.',
      icon: ShieldAlert,
      path: '/security'
    },
    {
      title: 'Connect Repository',
      description: 'Explore a public GitHub repository.',
      icon: GitBranch,
      path: '/repositories'
    },
    {
      title: 'Monitor Pipelines',
      description: 'Inspect available CI/CD workflow data.',
      icon: Workflow,
      path: '/pipelines'
    },
    {
      title: 'Analyze Deployment',
      description: 'Investigate build and deployment errors.',
      icon: Terminal,
      path: '/deployment'
    },
    {
      title: 'Generate Documentation',
      description: 'Create technical documentation.',
      icon: FileText,
      path: '/documentation'
    }
  ]

  return (
    <div className="dashboard">
      <section className="welcome-banner">
        <div>
          <span className="eyebrow">
            DEVELOPER INTELLIGENCE PLATFORM
          </span>

          <h1>Build better. Deploy smarter.</h1>

          <p>
            Review your code, identify security risks and
            streamline your development workflow with
            DevSentinel AI.
          </p>

          <Link to="/review" className="primary-button">
            Start Code Review
            <ArrowUpRight size={18} />
          </Link>
        </div>
      </section>

      <div className="stats-grid">
        <StatCard
          title="Repositories"
          value="0"
          description="Connected repositories"
          icon={GitBranch}
          color="#a78bfa"
        />

        <StatCard
          title="Code Reviews"
          value="0"
          description="Completed analyses"
          icon={Code2}
          color="#60a5fa"
        />

        <StatCard
          title="Detected Bugs"
          value="0"
          description="No analysis completed"
          icon={Bug}
          color="#fbbf24"
        />

        <StatCard
          title="Security Issues"
          value="0"
          description="No scan completed"
          icon={ShieldAlert}
          color="#f87171"
        />
      </div>

      <section className="section-heading">
        <h2>Developer Tools</h2>
        <p>Everything you need for a better development workflow.</p>
      </section>

      <div className="tools-grid">
        {actions.map(({ title, description, icon: Icon, path }) => (
          <Link to={path} className="tool-card" key={path}>
            <div className="tool-card-top">
              <Icon size={26} />
              <ArrowUpRight size={18} />
            </div>

            <h3>{title}</h3>
            <p>{description}</p>
          </Link>
        ))}
      </div>

      <section className="activity-panel">
        <h2>Recent Activity</h2>

        <div className="empty-state">
          <Code2 size={36} />
          <h3>No activity yet</h3>
          <p>Your completed code reviews will appear here.</p>
        </div>
      </section>
    </div>
  )
}
