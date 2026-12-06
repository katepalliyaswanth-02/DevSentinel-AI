import { useEffect, useState } from 'react'
import { ShieldCheck } from 'lucide-react'
import { checkHealth } from '../services/api'

export default function Header() {
  const [status, setStatus] = useState('Checking')

  useEffect(() => {
    const verify = async () => {
      try {
        await checkHealth()
        setStatus('Online')
      } catch {
        setStatus('Offline')
      }
    }

    void verify()

    const timer = setInterval(verify, 30000)

    return () => clearInterval(timer)
  }, [])

  return (
    <header className="header">
      <div className="header-title">
        <ShieldCheck size={20} />
        <span>Developer Workspace</span>
      </div>

      <div className="header-actions">
        <div className={`server-status ${status.toLowerCase()}`}>
          <span className="status-dot" />
          Backend {status}
        </div>

        <div className="avatar">DS</div>
      </div>
    </header>
  )
}