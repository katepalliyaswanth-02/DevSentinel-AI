import axios from 'axios'

import type {
  AnalysisResult,
  Repository
} from '../types'


const api = axios.create({

  baseURL:
    import.meta.env.VITE_API_URL ||
    'http://127.0.0.1:8000',

  timeout: 45000,

  headers: {
    'Content-Type': 'application/json'
  }

})


export const checkHealth = async () => {

  const response = await api.get(
    '/api/health'
  )

  return response.data
}


export const reviewCode = async (
  code: string,
  language: string = 'python'
): Promise<AnalysisResult> => {

  const response = await api.post(
    '/api/analysis/review',
    { code, language }
  )

  return response.data
}


export const connectRepository = async (
  url: string
): Promise<Repository> => {

  const response = await api.post(
    '/api/repositories/connect',
    { url }
  )

  return response.data
}


export const detectBugs = async (
  code: string
): Promise<AnalysisResult> => {

  const response = await api.post(
    '/api/scanner/bugs',
    {
      code,
      language: 'python'
    }
  )

  return response.data
}


export const scanSecurity = async (
  code: string
): Promise<AnalysisResult> => {

  const response = await api.post(
    '/api/scanner/security',
    {
      code,
      language: 'python'
    }
  )

  return response.data
}


export default api

export const generateTestCases = async (
  code: string,
  moduleName: string = 'solution'
): Promise<import('../types').TestGeneratorResult> => {

  const response = await api.post(
    '/api/tests/generate',
    {
      code,
      module_name: moduleName
    }
  )

  return response.data
}

export const monitorPipelines = async (
  url: string
): Promise<import('../types').PipelineResult> => {

  const response = await api.post(
    '/api/pipelines/monitor',
    { url }
  )

  return response.data
}


export const analyzeDeployment = async (
  logs: string,
  platform: import('../types').DeploymentPlatform = 'auto'
): Promise<import('../types').DeploymentResult> => {

  const response = await api.post(
    '/api/deployment/analyze',
    {
      logs,
      platform
    }
  )

  return response.data
}