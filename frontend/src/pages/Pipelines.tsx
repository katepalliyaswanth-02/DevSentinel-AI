import { useState } from 'react'
import axios from 'axios'

import {
  Workflow,
  CheckCircle,
  XCircle,
  Clock,
  GitBranch,
  RefreshCw,
  ExternalLink,
  Loader2,
  Activity,
  Link2
} from 'lucide-react'

import { monitorPipelines } from '../services/api'

import type {
  PipelineResult,
  WorkflowRun
} from '../types'


function getRunStatus(run: WorkflowRun) {

  if (run.status !== 'completed') {
    return run.status
  }

  return run.conclusion || 'unknown'
}


function getStatusClass(run: WorkflowRun) {

  if (run.status !== 'completed') {
    return 'running'
  }

  if (run.conclusion === 'success') {
    return 'success'
  }

  if (
    ['failure', 'timed_out', 'startup_failure']
      .includes(run.conclusion || '')
  ) {
    return 'failed'
  }

  return 'neutral'
}


export default function Pipelines() {

  const [url, setUrl] = useState(
    'https://github.com/fastapi/fastapi'
  )

  const [result, setResult] =
    useState<PipelineResult | null>(null)

  const [loading, setLoading] = useState(false)

  const [error, setError] = useState('')

  const [filter, setFilter] = useState('all')

  const [lastUpdated, setLastUpdated] = useState('')

  const [monitoredUrl, setMonitoredUrl] = useState('')


  const handleMonitor = async (
    targetUrl: string = url
  ) => {

    if (!targetUrl.trim()) {

      setError('Please enter a GitHub repository URL.')

      return
    }

    setLoading(true)
    setError('')
    setResult(null)
    setFilter('all')

    try {

      const data = await monitorPipelines(
        targetUrl.trim()
      )

      setResult(data)

      setMonitoredUrl(targetUrl.trim())

      setLastUpdated(
        new Date().toLocaleTimeString()
      )

    } catch (err) {

      if (axios.isAxiosError(err)) {

        const detail = err.response?.data?.detail

        setError(
          typeof detail === 'string'
            ? detail
            : 'Unable to retrieve GitHub workflows.'
        )

      } else {

        setError('Pipeline monitoring failed.')

      }

    } finally {

      setLoading(false)

    }
  }


  const stats = result
    ? [
        {
          label: 'Recent Runs',
          value: result.total_runs,
          icon: Workflow,
          color: 'purple'
        },
        {
          label: 'Successful',
          value: result.successful_runs,
          icon: CheckCircle,
          color: 'green'
        },
        {
          label: 'Failed',
          value: result.failed_runs,
          icon: XCircle,
          color: 'red'
        },
        {
          label: 'Pending / Running',
          value: result.running_runs,
          icon: Clock,
          color: 'yellow'
        }
      ]
    : []


  const visibleRuns = result?.workflows.filter(
    (run) =>
      filter === 'all' ||
      getStatusClass(run) === filter
  ) || []


  return (

    <div className="pipeline-page">

      <section className="section-heading">

        <h1>CI/CD Pipeline Monitoring</h1>

        <p>
          Monitor GitHub Actions workflows,
          build failures and deployment activity.
        </p>

      </section>


      <div className="scanner-banner">

        <Workflow size={32} />

        <div>

          <h3>GitHub Actions Integration</h3>

          <p>
            Retrieve real workflow execution
            information from public repositories.
          </p>

        </div>

        <span className="scanner-engine-status">
          GitHub API
        </span>

      </div>


      <section className="repository-connect">

        <div className="repository-connect-heading">

          <GitBranch size={28} />

          <div>

            <h2>Monitor Repository</h2>

            <p>
              Enter a public GitHub repository URL.
            </p>

          </div>

        </div>


        <form
          className="repository-form"
          onSubmit={(event) => {

            event.preventDefault()

            void handleMonitor()

          }}
        >

          <div className="repository-input">

            <Link2 size={20} />

            <input
              type="url"
              required
              value={url}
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

              <Activity size={18} />

            )}

            {loading ? 'Loading...' : 'Monitor Pipelines'}

          </button>

        </form>


        {error && (

          <p className="error-message">
            {error}
          </p>

        )}

      </section>


      {result ? (

        <>

          <div className="pipeline-heading">

            <div>

              <h2>{result.repository}</h2>

              <p>
                Last updated: {lastUpdated}
              </p>

            </div>


            <button
              className="secondary-button"
              disabled={loading}
              onClick={() =>
                void handleMonitor(monitoredUrl)
              }
            >

              <RefreshCw size={16} />

              Refresh

            </button>

          </div>


          <div className="pipeline-stats">

            {stats.map((stat) => {

              const Icon = stat.icon

              return (

                <article
                  className="pipeline-stat"
                  key={stat.label}
                >

                  <div
                    className={
                      `pipeline-icon ${stat.color}`
                    }
                  >

                    <Icon size={23} />

                  </div>

                  <strong>{stat.value}</strong>

                  <span>{stat.label}</span>

                </article>

              )

            })}

          </div>


          <section className="pipeline-success-card">

            <div className="pipeline-success-heading">

              <div>

                <h3>Workflow Success Rate</h3>

                <p>
                  Based on successful and failed
                  runs in the retrieved sample.
                </p>

              </div>

              <strong>
                {result.successful_runs +
                  result.failed_runs > 0
                  ? `${result.success_rate}%`
                  : 'N/A'}
              </strong>

            </div>


            <div className="score-track">

              <div
                className="pipeline-success-fill"
                style={{
                  width: `${result.success_rate}%`
                }}
              />

            </div>

            <p className="pipeline-other">

              Other completed runs:
              {' '}{result.other_runs}

            </p>

          </section>


          <section className="pipeline-table-panel">

            <div className="pipeline-table-heading">

              <h3>
                Recent Workflow Runs
                ({visibleRuns.length})
              </h3>

              <select
                value={filter}
                onChange={(event) =>
                  setFilter(event.target.value)
                }
              >

                <option value="all">
                  All Workflows
                </option>

                <option value="success">
                  Successful
                </option>

                <option value="failed">
                  Failed
                </option>

                <option value="running">
                  Pending / Running
                </option>

                <option value="neutral">
                  Other
                </option>

              </select>

            </div>


            <div className="pipeline-table-scroll">

              <table className="pipeline-table">

                <thead>

                  <tr>
                    <th>Workflow</th>
                    <th>Status</th>
                    <th>Branch</th>
                    <th>Event</th>
                    <th>Commit</th>
                    <th>Created</th>
                    <th>Action</th>
                  </tr>

                </thead>


                <tbody>

                  {visibleRuns.map((run) => (

                    <tr key={run.id}>

                      <td>

                        <strong>{run.name}</strong>

                        <small>
                          Run #{run.run_number}
                        </small>

                      </td>


                      <td>

                        <span
                          className={
                            `pipeline-status ${getStatusClass(run)}`
                          }
                        >

                          {getRunStatus(run)
                            .replaceAll('_', ' ')}

                        </span>

                      </td>


                      <td>

                        <span className="pipeline-branch">

                          <GitBranch size={14} />

                          {run.branch}

                        </span>

                      </td>


                      <td>{run.event}</td>


                      <td>

                        <code className="commit-tag">

                          {run.commit_sha.slice(0, 7)}

                        </code>

                      </td>


                      <td>

                        {run.created_at
                          ? new Date(
                              run.created_at
                            ).toLocaleDateString()
                          : 'Unknown'}

                      </td>


                      <td>

                        <a
                          href={run.html_url}
                          target="_blank"
                          rel="noopener noreferrer"
                          className="pipeline-view-link"
                        >

                          View

                          <ExternalLink size={14} />

                        </a>

                      </td>

                    </tr>

                  ))}

                </tbody>

              </table>

            </div>


            {visibleRuns.length === 0 && (

              <div className="empty-state">

                <Workflow size={42} />

                <p>
                  No workflow runs found for
                  the selected filter.
                </p>

              </div>

            )}

          </section>

        </>

      ) : (

        <section className="repository-empty">

          {loading ? (

            <Loader2
              size={48}
              className="animate-spin"
            />

          ) : (

            <Workflow size={55} />

          )}

          <h2>

            {loading
              ? 'Retrieving GitHub Workflows...'
              : 'No Pipeline Data Loaded'}

          </h2>

          <p>
            Connect a public GitHub repository
            to monitor its recent CI/CD workflows.
          </p>

        </section>

      )}

    </div>

  )

}