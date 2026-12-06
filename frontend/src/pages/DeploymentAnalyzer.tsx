import { useState } from 'react'
import axios from 'axios'

import {
  Terminal,
  AlertTriangle,
  AlertCircle,
  CheckCircle,
  Loader2,
  Download,
  Trash2,
  Server,
  FileText,
  Wrench
} from 'lucide-react'

import { analyzeDeployment } from '../services/api'

import type {
  DeploymentPlatform,
  DeploymentResult
} from '../types'


const sampleLogs = `==> Deploying application
==> Installing dependencies
Starting Python backend

Traceback (most recent call last):
  File "app/main.py", line 1, in <module>
ModuleNotFoundError: No module named 'fastapi'

ERROR: DATABASE_URL environment variable not set
ERROR: No open ports detected

==> Build failed
`


export default function DeploymentAnalyzer() {

  const [logs, setLogs] = useState(sampleLogs)

  const [platform, setPlatform] =
    useState<DeploymentPlatform>('auto')

  const [result, setResult] =
    useState<DeploymentResult | null>(null)

  const [loading, setLoading] = useState(false)

  const [error, setError] = useState('')


  const handleAnalyze = async () => {

    if (!logs.trim()) {

      setError('Please enter deployment logs.')

      return
    }

    setLoading(true)
    setError('')
    setResult(null)

    try {

      const data = await analyzeDeployment(
        logs,
        platform
      )

      setResult(data)

    } catch (err) {

      if (axios.isAxiosError(err)) {

        const detail = err.response?.data?.detail

        setError(
          typeof detail === 'string'
            ? detail
            : 'Unable to analyze deployment logs.'
        )

      } else {

        setError('Deployment analysis failed.')

      }

    } finally {

      setLoading(false)

    }
  }


  const downloadReport = () => {

    if (!result) return

    const report = [
      'DEVSENTINEL AI',
      'DEPLOYMENT ANALYSIS REPORT',
      '================================',
      '',
      `Platform: ${result.platform}`,
      `Status: ${result.status}`,
      `Total Lines: ${result.total_lines}`,
      `Total Issues: ${result.total_issues}`,
      `Critical: ${result.critical}`,
      `High: ${result.high}`,
      `Medium: ${result.medium}`,
      '',
      result.summary,
      '',
      ...result.issues.flatMap((issue, index) => [
        `${index + 1}. ${issue.title}`,
        `Severity: ${issue.severity}`,
        `Category: ${issue.category}`,
        `Line: ${issue.line}`,
        `Probable Root Cause: ${issue.root_cause}`,
        'Recommended Solutions:',
        ...issue.solution.map(
          (step, i) => `${i + 1}. ${step}`
        ),
        ''
      ]),
      'GENERAL RECOMMENDATIONS',
      ...result.recommendations.map(
        (item, i) => `${i + 1}. ${item}`
      )
    ].join('\n')

    const blob = new Blob(
      [report],
      { type: 'text/plain' }
    )

    const url = URL.createObjectURL(blob)

    const link = document.createElement('a')

    link.href = url
    link.download = 'devsentinel-deployment-report.txt'

    link.click()

    URL.revokeObjectURL(url)
  }


  return (

    <div className="deployment-page">

      <section className="section-heading">

        <h1>Deployment Failure Analyzer</h1>

        <p>
          Identify probable deployment failures,
          configuration errors and recommended fixes.
        </p>

      </section>


      <div className="scanner-banner">

        <Terminal size={32} />

        <div>

          <h3>Deployment Diagnostic Engine</h3>

          <p>
            Analyze Python, Node.js, Docker,
            Render and Vercel deployment logs.
          </p>

        </div>

        <span className="scanner-engine-status">
          Rule-Based Engine
        </span>

      </div>


      <div className="review-grid">

        <section className="review-panel">

          <div className="review-toolbar">

            <h3>Deployment Logs</h3>

            <span className="language-tag">
              LOG
            </span>

          </div>


          <div className="deployment-platform">

            <label htmlFor="deployment-platform">
              Deployment Platform
            </label>

            <select
              id="deployment-platform"
              value={platform}
              disabled={loading}
              onChange={(event) => {

                setPlatform(
                  event.target.value as DeploymentPlatform
                )

                setResult(null)

              }}
            >

              <option value="auto">
                Auto Detect
              </option>

              <option value="python">
                Python / FastAPI
              </option>

              <option value="nodejs">
                Node.js
              </option>

              <option value="docker">
                Docker
              </option>

              <option value="render">
                Render
              </option>

              <option value="vercel">
                Vercel
              </option>

            </select>

          </div>


          <div className="deployment-privacy-note">

            Remove passwords, API keys and other
            sensitive information before submitting logs.

          </div>


          <textarea
            className="source-editor deployment-editor"
            value={logs}
            maxLength={100000}
            disabled={loading}
            spellCheck={false}
            placeholder="Paste your deployment error logs..."
            onChange={(event) => {

              setLogs(event.target.value)
              setResult(null)

            }}
          />


          <div className="deployment-log-count">

            {logs.length.toLocaleString()} / 100,000 characters

          </div>


          <div className="review-actions">

            <button
              className="secondary-button"
              disabled={loading}
              onClick={() => {

                setLogs(sampleLogs)
                setPlatform('auto')
                setResult(null)
                setError('')

              }}
            >
              Load Sample
            </button>


            <button
              className="secondary-button"
              disabled={loading}
              onClick={() => {

                setLogs('')
                setResult(null)
                setError('')

              }}
            >

              <Trash2 size={16} />

              Clear

            </button>


            <button
              className="primary-button"
              disabled={loading}
              onClick={handleAnalyze}
            >

              {loading ? (

                <Loader2
                  size={18}
                  className="animate-spin"
                />

              ) : (

                <Terminal size={18} />

              )}

              {loading
                ? 'Analyzing...'
                : 'Analyze Logs'}

            </button>

          </div>


          {error && (

            <p className="error-message">
              {error}
            </p>

          )}

        </section>


        <section className="review-panel">

          <div className="review-toolbar">

            <h3>Diagnostic Results</h3>

            <span className="language-tag">
              REPORT
            </span>

          </div>


          {!result ? (

            <div className="empty-state">

              {loading ? (

                <Loader2
                  size={48}
                  className="animate-spin"
                />

              ) : (

                <Terminal size={50} />

              )}

              <h3>
                {loading
                  ? 'Analyzing deployment logs...'
                  : 'Ready to Analyze'}
              </h3>

              <p>
                Submit deployment logs to identify
                known error patterns and solutions.
              </p>

            </div>

          ) : (

            <div className="result-content">

              <div className="deployment-result-heading">

                <div>

                  <Server size={20} />

                  <strong>
                    Platform: {result.platform}
                  </strong>

                </div>

                <span
                  className={
                    `deployment-status ${result.status}`
                  }
                >

                  {result.status.replaceAll('_', ' ')}

                </span>

              </div>


              <div className="deployment-stats">

                <article className="deployment-stat">

                  <FileText size={22} />

                  <strong>{result.total_issues}</strong>

                  <span>Total Issues</span>

                </article>


                <article className="deployment-stat critical">

                  <AlertCircle size={22} />

                  <strong>{result.critical}</strong>

                  <span>Critical</span>

                </article>


                <article className="deployment-stat high">

                  <AlertTriangle size={22} />

                  <strong>{result.high}</strong>

                  <span>High</span>

                </article>


                <article className="deployment-stat medium">

                  <AlertTriangle size={22} />

                  <strong>{result.medium}</strong>

                  <span>Medium</span>

                </article>

              </div>


              <div className="deployment-summary">

                <p>{result.summary}</p>

                <small>
                  {result.total_lines} log lines analyzed
                </small>

              </div>


              {result.issues.length === 0 && (

                <div className="deployment-no-issues">

                  <CheckCircle size={28} />

                  <h3>No Known Errors Detected</h3>

                  <p>
                    Verify the deployment status
                    and application health manually.
                  </p>

                </div>

              )}


              <div className="deployment-issues">

                {result.issues.map((issue) => (

                  <article
                    key={issue.title}
                    className={
                      `deployment-issue ${issue.severity}`
                    }
                  >

                    <div className="deployment-issue-header">

                      <h3>{issue.title}</h3>

                      <span
                        className={
                          `deployment-severity ${issue.severity}`
                        }
                      >

                        {issue.severity}

                      </span>

                    </div>


                    <div className="deployment-issue-meta">

                      <span>{issue.category}</span>

                      <span>Line {issue.line}</span>

                    </div>


                    <h4>Probable Root Cause</h4>

                    <p>{issue.root_cause}</p>


                    <h4>

                      <Wrench size={15} />

                      Recommended Solutions

                    </h4>


                    <ol>

                      {issue.solution.map((step, index) => (

                        <li key={index}>
                          {step}
                        </li>

                      ))}

                    </ol>

                  </article>

                ))}

              </div>


              <div className="deployment-recommendations">

                <h3>General Recommendations</h3>

                <ul>

                  {result.recommendations.map(
                    (item, index) => (

                      <li key={index}>
                        {item}
                      </li>

                    )
                  )}

                </ul>

              </div>


              <button
                className="primary-button"
                onClick={downloadReport}
              >

                <Download size={18} />

                Download Analysis Report

              </button>

            </div>

          )}

        </section>

      </div>

    </div>

  )

}