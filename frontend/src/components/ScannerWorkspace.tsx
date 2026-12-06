import { useState } from 'react'

import axios from 'axios'

import {
  Bug,
  ShieldAlert,
  CheckCircle,
  Loader2,
  Download,
  Trash2,
  Upload
} from 'lucide-react'

import type { AnalysisResult } from '../types'


interface ScannerProps {

  title: string

  description: string

  mode: 'bug' | 'security'

  sampleCode: string

  scan: (
    code: string
  ) => Promise<AnalysisResult>

}


export default function ScannerWorkspace({
  title,
  description,
  mode,
  sampleCode,
  scan
}: ScannerProps) {

  const [code, setCode] = useState(sampleCode)

  const [result, setResult] =
    useState<AnalysisResult | null>(null)

  const [loading, setLoading] = useState(false)

  const [error, setError] = useState('')

  const [filter, setFilter] = useState('all')

  const Icon = mode === 'bug'
    ? Bug
    : ShieldAlert


  const handleScan = async () => {

    if (!code.trim()) {

      setError('Please enter Python source code.')

      return
    }

    setLoading(true)
    setError('')
    setResult(null)
    setFilter('all')

    try {

      const data = await scan(code)

      setResult(data)

    } catch (err) {

      if (axios.isAxiosError(err)) {

        const detail = err.response?.data?.detail

        setError(
          typeof detail === 'string'
            ? detail
            : 'Scan failed. Check the backend connection.'
        )

      } else {

        setError('Unable to complete the scan.')

      }

    } finally {

      setLoading(false)

    }
  }


  const handleFile = async (
    file: File | undefined
  ) => {

    if (!file) return

    if (!file.name.toLowerCase().endsWith('.py')) {

      setError('Please select a Python .py file.')

      return
    }

    if (file.size > 200000) {

      setError('The selected file is too large.')

      return
    }

    try {

      const content = await file.text()

      if (content.length > 50000) {

        setError(
          'Source code must not exceed 50,000 characters.'
        )

        return
      }

      setCode(content)
      setResult(null)
      setError('')

    } catch {

      setError('Unable to read the selected file.')

    }
  }


  const downloadReport = () => {

    if (!result) return

    const blob = new Blob(
      [JSON.stringify(result, null, 2)],
      { type: 'application/json' }
    )

    const url = URL.createObjectURL(blob)

    const link = document.createElement('a')

    link.href = url

    link.download =
      `devsentinel-${mode}-report.json`

    link.click()

    URL.revokeObjectURL(url)
  }


  const visibleIssues = result?.issues.filter(
    (issue) =>
      filter === 'all' ||
      issue.severity === filter
  ) || []


  const severities = [
    'critical',
    'high',
    'medium',
    'low'
  ] as const


  return (

    <div className="scanner-page">

      <section className="section-heading">

        <h1 className="text-3xl font-bold">
          {title}
        </h1>

        <p>{description}</p>

      </section>


      <div className="scanner-banner">

        <Icon size={30} />

        <div>

          <h3>
            {mode === 'bug'
              ? 'Static Bug Analysis Engine'
              : 'Bandit Security Analysis Engine'}
          </h3>

          <p>
            Analyze Python source code without
            executing it.
          </p>

        </div>

        <span className="scanner-engine-status">
          Static Analysis
        </span>

      </div>


      <div className="review-grid">

        <section className="review-panel">

          <div className="review-toolbar">

            <h3>Source Code</h3>

            <span className="language-tag">
              Python
            </span>

          </div>


          <div className="scanner-editor-tools">

            <label className="secondary-button">

              <Upload size={15} />

              Upload Python File

              <input
                type="file"
                accept=".py"
                hidden
                disabled={loading}
                onChange={(event) => {

                  void handleFile(
                    event.target.files?.[0]
                  )

                  event.target.value = ''

                }}
              />

            </label>


            <button
              className="secondary-button"
              disabled={loading}
              onClick={() => {

                setCode('')
                setResult(null)
                setError('')

              }}
            >

              <Trash2 size={15} />

              Clear

            </button>

          </div>


          <textarea
            className="source-editor"
            value={code}
            maxLength={50000}
            spellCheck={false}
            disabled={loading}
            onChange={(event) => {

              setCode(event.target.value)
              setResult(null)

            }}
            placeholder="Paste your Python source code..."
          />


          <div className="scanner-editor-footer">

            <span>
              {code ? code.split('\n').length : 0}
              {' '}lines
            </span>

            <span>
              {code.length.toLocaleString()}
              {' '}/ 50,000 characters
            </span>

          </div>


          <div className="review-actions">

            <button
              className="secondary-button"
              disabled={loading}
              onClick={() => {

                setCode(sampleCode)
                setResult(null)
                setError('')

              }}
            >
              Load Sample
            </button>


            <button
              className="primary-button"
              disabled={loading}
              onClick={handleScan}
            >

              {loading ? (

                <Loader2
                  size={18}
                  className="animate-spin"
                />

              ) : (

                <Icon size={18} />

              )}

              {loading
                ? 'Scanning...'
                : mode === 'bug'
                  ? 'Detect Bugs'
                  : 'Scan Security'}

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

            <h3>Scan Results</h3>

            {result && (

              <button
                className="secondary-button"
                onClick={downloadReport}
              >

                <Download size={16} />

                Export

              </button>

            )}

          </div>


          {!result ? (

            <div className="empty-state">

              <Icon size={48} />

              <h3>
                {loading
                  ? 'Scanning source code...'
                  : 'Ready to Scan'}
              </h3>

              <p>
                Submit your Python code to
                generate a detailed report.
              </p>

            </div>

          ) : (

            <div className="result-content">

              <div className="quality-score">

                <span>
                  {mode === 'bug'
                    ? 'Bug Quality Score'
                    : 'Security Score'}
                </span>

                <h1>{result.score}/100</h1>

                <div className="score-track">

                  <div
                    className="score-fill"
                    style={{
                      width: `${result.score}%`
                    }}
                  />

                </div>

              </div>


              <div className="scanner-severity-grid">

                {severities.map((severity) => (

                  <div
                    className="scanner-severity-stat"
                    key={severity}
                  >

                    <span
                      className={
                        `severity ${severity}`
                      }
                    >
                      {severity}
                    </span>

                    <strong>

                      {result.issues.filter(
                        (issue) =>
                          issue.severity === severity
                      ).length}

                    </strong>

                  </div>

                ))}

              </div>


              <div className="scanner-filter">

                <h3>
                  Findings ({result.total_issues})
                </h3>

                <select
                  value={filter}
                  onChange={(event) =>
                    setFilter(event.target.value)
                  }
                >

                  <option value="all">
                    All Severities
                  </option>

                  <option value="critical">
                    Critical
                  </option>

                  <option value="high">
                    High
                  </option>

                  <option value="medium">
                    Medium
                  </option>

                  <option value="low">
                    Low
                  </option>

                </select>

              </div>


              {visibleIssues.length === 0 && (

                <div className="empty-state">

                  <CheckCircle size={38} />

                  <p>
                    No findings for the selected filter.
                  </p>

                </div>

              )}


              {visibleIssues.map((issue, index) => (

                <article
                  className="issue-card"
                  key={index}
                >

                  <div className="issue-header">

                    <h4>{issue.title}</h4>

                    <span
                      className={
                        `severity ${issue.severity}`
                      }
                    >
                      {issue.severity}
                    </span>

                  </div>

                  <small>
                    Line {issue.line}
                    {' · '}
                    {issue.category}
                  </small>

                  <p>{issue.description}</p>

                  <div className="recommendation">

                    <strong>Recommendation:</strong>

                    {' '}{issue.recommendation}

                  </div>

                </article>

              ))}

            </div>

          )}

        </section>

      </div>

    </div>

  )

}