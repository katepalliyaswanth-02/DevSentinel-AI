import { useState } from 'react'
import axios from 'axios'

import {
  FlaskConical,
  Code2,
  Copy,
  Download,
  Loader2,
  CheckCircle,
  FileCode,
  Trash2
} from 'lucide-react'

import { generateTestCases } from '../services/api'

import type {
  TestGeneratorResult
} from '../types'


const sampleCode = `def add(a, b):
    return a + b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def is_even(number):
    return number % 2 == 0
`


export default function TestGenerator() {

  const [code, setCode] = useState(sampleCode)

  const [moduleName, setModuleName] =
    useState('calculator')

  const [result, setResult] =
    useState<TestGeneratorResult | null>(null)

  const [loading, setLoading] = useState(false)

  const [error, setError] = useState('')

  const [copied, setCopied] = useState(false)


  const handleGenerate = async () => {

    if (!code.trim()) {

      setError('Please enter Python source code.')

      return
    }

    setLoading(true)
    setError('')
    setResult(null)
    setCopied(false)

    try {

      const data = await generateTestCases(
        code,
        moduleName
      )

      setResult(data)

    } catch (err) {

      if (axios.isAxiosError(err)) {

        const detail = err.response?.data?.detail

        setError(
          typeof detail === 'string'
            ? detail
            : 'Invalid input or backend connection failed.'
        )

      } else {

        setError('Unable to generate test cases.')

      }

    } finally {

      setLoading(false)

    }
  }


  const copyTests = async () => {

    if (!result) return

    try {

      await navigator.clipboard.writeText(
        result.generated_tests
      )

      setCopied(true)

    } catch {

      setError('Unable to copy generated tests.')

    }
  }


  const downloadTests = () => {

    if (!result) return

    const blob = new Blob(
      [result.generated_tests],
      { type: 'text/plain' }
    )

    const url = URL.createObjectURL(blob)

    const link = document.createElement('a')

    link.href = url

    link.download = `test_${moduleName}.py`

    link.click()

    URL.revokeObjectURL(url)
  }


  return (

    <div className="test-generator-page">

      <section className="section-heading">

        <h1>Test Case Generator</h1>

        <p>
          Automatically generate Python unit test
          templates using static source code analysis.
        </p>

      </section>


      <div className="scanner-banner">

        <FlaskConical size={32} />

        <div>

          <h3>Automated Pytest Generator</h3>

          <p>
            Detect Python functions and generate
            structured unit test templates.
          </p>

        </div>

        <span className="scanner-engine-status">
          AST Engine
        </span>

      </div>


      <div className="review-grid">

        <section className="review-panel">

          <div className="review-toolbar">

            <h3>Python Source Code</h3>

            <span className="language-tag">
              Python
            </span>

          </div>


          <div className="test-module-input">

            <label htmlFor="module-name">
              Python Module Name
            </label>

            <input
              id="module-name"
              value={moduleName}
              maxLength={100}
              disabled={loading}
              placeholder="calculator"
              onChange={(event) => {

                setModuleName(event.target.value)
                setResult(null)
                setCopied(false)

              }}
            />

            <small>
              Example: calculator for calculator.py
            </small>

          </div>


          <textarea
            className="source-editor"
            value={code}
            maxLength={50000}
            disabled={loading}
            spellCheck={false}
            placeholder="Paste your Python code..."
            onChange={(event) => {

              setCode(event.target.value)
              setResult(null)
              setCopied(false)

            }}
          />


          <div className="review-actions">

            <button
              className="secondary-button"
              disabled={loading}
              onClick={() => {

                setCode(sampleCode)
                setModuleName('calculator')
                setResult(null)
                setError('')
                setCopied(false)

              }}
            >
              Load Sample
            </button>


            <button
              className="secondary-button"
              disabled={loading}
              onClick={() => {

                setCode('')
                setResult(null)
                setError('')
                setCopied(false)

              }}
            >

              <Trash2 size={16} />

              Clear

            </button>


            <button
              className="primary-button"
              disabled={loading}
              onClick={handleGenerate}
            >

              {loading ? (

                <Loader2
                  size={18}
                  className="animate-spin"
                />

              ) : (

                <FlaskConical size={18} />

              )}

              {loading
                ? 'Generating...'
                : 'Generate Tests'}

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

            <h3>Generated Test Cases</h3>

            <span className="language-tag">
              Pytest
            </span>

          </div>


          {!result ? (

            <div className="empty-state">

              <FlaskConical size={50} />

              <h3>
                {loading
                  ? 'Generating tests...'
                  : 'Ready to Generate'}
              </h3>

              <p>
                Enter Python source code to
                generate unit test templates.
              </p>

            </div>

          ) : (

            <div className="result-content">

              <div className="test-summary-grid">

                <article className="test-summary-card">

                  <Code2 size={22} />

                  <strong>
                    {result.total_functions}
                  </strong>

                  <span>Functions Detected</span>

                </article>


                <article className="test-summary-card">

                  <FlaskConical size={22} />

                  <strong>
                    {result.total_tests}
                  </strong>

                  <span>Tests Generated</span>

                </article>

              </div>


              <div className="test-function-list">

                <h3>Detected Functions</h3>

                {result.functions.length === 0 && (
                  <p>No top-level functions detected.</p>
                )}

                {result.functions.map((fn) => (

                  <div
                    className="test-function-item"
                    key={`${fn.name}-${fn.line}`}
                  >

                    <FileCode size={18} />

                    <div>

                      <strong>

                        {fn.is_async ? 'async ' : ''}

                        {fn.name}(
                        {fn.parameters.join(', ')})

                      </strong>

                      <small>Line {fn.line}</small>

                    </div>

                  </div>

                ))}

              </div>


              <div className="test-output-actions">

                <button
                  className="secondary-button"
                  onClick={copyTests}
                >

                  {copied
                    ? <CheckCircle size={16} />
                    : <Copy size={16} />}

                  {copied ? 'Copied' : 'Copy'}

                </button>


                <button
                  className="primary-button"
                  onClick={downloadTests}
                >

                  <Download size={16} />

                  Download Tests

                </button>

              </div>


              <pre className="generated-code">

                <code>
                  {result.generated_tests}
                </code>

              </pre>


              <div className="recommendation">

                <strong>Developer Note:</strong>

                {' '}Review generated tests and
                replace TODO placeholders before
                executing them. Review the source
                module before importing it.

              </div>

            </div>

          )}

        </section>

      </div>

    </div>

  )

}