export interface Issue {
  title: string
  description: string
  severity: 'critical' | 'high' | 'medium' | 'low'
  category: string
  line: number
  recommendation: string
}

export interface AnalysisResult {
  language: string
  score: number
  total_lines: number
  total_issues: number
  bugs: number
  security_issues: number
  quality_issues: number
  issues: Issue[]
}

export interface Repository {
  name: string
  full_name: string
  description: string
  owner: string
  avatar_url: string
  html_url: string
  language: string
  stars: number
  forks: number
  open_issues: number
  watchers: number
  default_branch: string
  license: string
  size: number
  created_at: string
  updated_at: string
  archived: boolean
}



export interface FunctionInfo {
  name: string
  parameters: string[]
  line: number
  is_async: boolean
}

export interface TestGeneratorResult {
  total_functions: number
  total_tests: number
  functions: FunctionInfo[]
  generated_tests: string
  framework: string
}


export interface WorkflowRun {
  id: number
  name: string
  run_number: number
  status: string
  conclusion: string | null
  branch: string
  event: string
  commit_sha: string
  created_at: string
  updated_at: string
  html_url: string
}

export interface PipelineResult {
  repository: string
  total_runs: number
  successful_runs: number
  failed_runs: number
  running_runs: number
  other_runs: number
  success_rate: number
  workflows: WorkflowRun[]
}

export type DeploymentPlatform =
  | 'auto'
  | 'python'
  | 'nodejs'
  | 'docker'
  | 'render'
  | 'vercel'

export interface DeploymentIssue {
  title: string
  severity: string
  category: string
  line: number
  root_cause: string
  solution: string[]
}

export interface DeploymentResult {
  platform: string
  status: string
  total_lines: number
  total_issues: number
  critical: number
  high: number
  medium: number
  issues: DeploymentIssue[]
  summary: string
  recommendations: string[]
}