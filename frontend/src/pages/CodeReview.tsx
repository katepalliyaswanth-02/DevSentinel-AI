import { useState } from 'react'

import {
  Code2,
  ShieldAlert,
  Bug,
  CheckCircle,
  Loader2,
  Download
} from 'lucide-react'

import { reviewCode } from '../services/api'
import type { AnalysisResult } from '../types'

const sampleCode = `password = "demo123"

def calculate():
    return 10 / 0

eval("2 + 2")
`

export default function CodeReview() {

  const [code, setCode] = useState(sampleCode)

  const [result, setResult] =
    useState<AnalysisResult | null>(null)

  const [loading, setLoading] = useState(false)

  const [error, setError] = useState('')

  const handleReview = async () => {

    if (!code.trim()) {
      setError('Please enter source code.')
      return
    }

    setLoading(true)
    setError('')
    setResult(null)

    try {
      const data = await reviewCode(code)
      setResult(data)
    } catch {
      setError(
        'Analysis failed. Check your backend connection.'
      )
    } finally {
      setLoading(false)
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
    link.download = 'devsentinel-report.json'
    link.click()

    URL.revokeObjectURL(url)
  }

  return (
    <div className="review-page">

      <section className="section-heading">
        <h1 className="text-3xl font-bold">
          Intelligent Code Review
        </h1>

        <p>
          Analyze source code for bugs, security risks
          and quality issues.
        </p>
      </section>

      <div className="review-grid">

        <section className="review-panel">

          <div className="review-toolbar">
            <h3>Source Code</h3>

            <span className="language-tag">
              Python
            </span>
          </div>

          <textarea
            className="source-editor"
            value={code}
            maxLength={50000}
            spellCheck={false}
            onChange={(event) =>
              setCode(event.target.value)
            }
            placeholder="Paste your Python code here..."
          />

          <div className="review-actions">

            <button
              className="secondary-button"
              onClick={() => setCode(sampleCode)}
            >
              Load Sample
            </button>

            <button
              className="primary-button"
              onClick={handleReview}
              disabled={loading}
            >
              {loading ? (
                <Loader2
                  size={18}
                  className="animate-spin"
                />
              ) : (
                <Code2 size={18} />
              )}

              {loading
                ? 'Analyzing...'
                : 'Analyze Code'}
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
            <h3>Analysis Results</h3>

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
              <ShieldAlert size={42} />

              <h3>Ready to analyze</h3>

              <p>
                Submit your source code to generate
                an analysis report.
              </p>
            </div>

          ) : (

            <div className="result-content">

              <div className="quality-score">
                <span>Code Quality Score</span>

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

              <div className="result-stats">

                <div>
                  <Bug size={20} />
                  <strong>{result.bugs}</strong>
                  <span>Bugs</span>
                </div>

                <div>
                  <ShieldAlert size={20} />
                  <strong>
                    {result.security_issues}
                  </strong>
                  <span>Security</span>
                </div>

                <div>
                  <Code2 size={20} />
                  <strong>
                    {result.quality_issues}
                  </strong>
                  <span>Quality</span>
                </div>

              </div>

              <h3 className="findings-title">
                Findings ({result.total_issues})
              </h3>

              {result.issues.length === 0 && (
                <div className="empty-state">
                  <CheckCircle size={36} />
                  <p>No issues detected by current rules.</p>
                </div>
              )}

              {result.issues.map((issue, index) => (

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
                    Line {issue.line} · {issue.category}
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