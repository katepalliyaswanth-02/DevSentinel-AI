import { useState } from 'react'
import axios from 'axios'

import {
  GitBranch,
  GitFork,
  Star,
  CircleDot,
  Code2,
  Eye,
  Scale,
  ExternalLink,
  Loader2,
  Link2,
  Database
} from 'lucide-react'

import { connectRepository } from '../services/api'
import type { Repository } from '../types'


export default function Repositories() {

  const [url, setUrl] = useState('')

  const [repository, setRepository] =
    useState<Repository | null>(null)

  const [loading, setLoading] = useState(false)

  const [error, setError] = useState('')


  const handleConnect = async () => {

    if (!url.trim()) {
      setError('Please enter a GitHub repository URL.')
      return
    }

    setLoading(true)
    setError('')
    setRepository(null)

    try {

      const data = await connectRepository(url.trim())

      setRepository(data)

    } catch (err) {

      if (axios.isAxiosError(err)) {

        const detail = err.response?.data?.detail

        setError(
          typeof detail === 'string'
            ? detail
            : 'Unable to connect to the repository.'
        )

      } else {

        setError('Something went wrong.')

      }

    } finally {

      setLoading(false)

    }
  }


  const stats = repository
    ? [
        {
          label: 'Stars',
          value: repository.stars.toLocaleString(),
          icon: Star
        },
        {
          label: 'Forks',
          value: repository.forks.toLocaleString(),
          icon: GitFork
        },
        {
          label: 'Open Issues',
          value: repository.open_issues.toLocaleString(),
          icon: CircleDot
        },
        {
          label: 'Watchers',
          value: repository.watchers.toLocaleString(),
          icon: Eye
        },
        {
          label: 'Language',
          value: repository.language,
          icon: Code2
        },
        {
          label: 'Default Branch',
          value: repository.default_branch,
          icon: GitBranch
        },
        {
          label: 'License',
          value: repository.license,
          icon: Scale
        },
        {
          label: 'Repository Size',
          value: `${repository.size.toLocaleString()} KB`,
          icon: Database
        }
      ]
    : []


  return (

    <div className="repository-page">

      <section className="section-heading">

        <h1 className="text-3xl font-bold">
          GitHub Repositories
        </h1>

        <p>
          Connect public GitHub repositories and
          explore repository information.
        </p>

      </section>


      <section className="repository-connect">

        <div className="repository-connect-heading">

          <GitBranch size={28} />

          <div>

            <h2>Connect Repository</h2>

            <p>
              Enter a public GitHub repository URL.
            </p>

          </div>

        </div>


        <form
          className="repository-form"
          onSubmit={(event) => {
            event.preventDefault()
            void handleConnect()
          }}
        >

          <div className="repository-input">

            <Link2 size={20} />

            <input
              type="url"
              value={url}
              required
              maxLength={500}
              disabled={loading}
              placeholder="https://github.com/owner/repository"
              onChange={(event) =>
                setUrl(event.target.value)
              }
            />

          </div>


          <button
            type="submit"
            className="primary-button"
            disabled={loading}
          >

            {loading ? (

              <Loader2
                size={18}
                className="animate-spin"
              />

            ) : (

              <GitBranch size={18} />

            )}

            {loading ? 'Connecting...' : 'Connect'}

          </button>

        </form>


        <button
          type="button"
          className="secondary-button"
          disabled={loading}
          onClick={() =>
            setUrl('https://github.com/psf/requests')
          }
        >
          Load Example Repository
        </button>


        {error && (

          <p className="error-message">
            {error}
          </p>

        )}

      </section>


      {repository ? (

        <>

          <section className="repository-profile">

            <img
              src={repository.avatar_url}
              alt={`${repository.owner} avatar`}
              className="repository-avatar"
            />

            <div className="repository-info">

              <h2>{repository.full_name}</h2>

              <p>
                {repository.description ||
                  'No description available.'}
              </p>

              <span className="repository-status">

                {repository.archived
                  ? 'Archived Repository'
                  : 'Public Repository'}

              </span>

            </div>


            <a
              href={repository.html_url}
              target="_blank"
              rel="noopener noreferrer"
              className="secondary-button"
            >

              <ExternalLink size={16} />

              View on GitHub

            </a>

          </section>


          <section className="repository-stats">

            {stats.map((stat) => {

              const Icon = stat.icon

              return (

                <article
                  className="repository-stat"
                  key={stat.label}
                >

                  <Icon size={24} />

                  <span>{stat.label}</span>

                  <strong>{stat.value}</strong>

                </article>

              )

            })}

          </section>


          <section className="repository-details">

            <h3>Repository Information</h3>

            <div>

              <span>Owner</span>

              <strong>{repository.owner}</strong>

            </div>


            <div>

              <span>Created Date</span>

              <strong>
                {new Date(
                  repository.created_at
                ).toLocaleDateString()}
              </strong>

            </div>


            <div>

              <span>Last Updated</span>

              <strong>
                {new Date(
                  repository.updated_at
                ).toLocaleDateString()}
              </strong>

            </div>

          </section>

        </>

      ) : (

        <section className="repository-empty">

          <GitBranch size={55} />

          <h2>
            {loading
              ? 'Connecting Repository...'
              : 'No Repository Connected'}
          </h2>

          <p>
            Connect a public GitHub repository to
            view its information and statistics.
          </p>

        </section>

      )}

    </div>

  )

}