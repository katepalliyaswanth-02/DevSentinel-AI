import {
  BrowserRouter,
  Routes,
  Route,
  Link
} from 'react-router-dom'

import { Construction } from 'lucide-react'

import DashboardLayout from './layouts/DashboardLayout'

import Dashboard from './pages/Dashboard'
import Repositories from './pages/Repositories'
import CodeReview from './pages/CodeReview'
import BugDetection from './pages/BugDetection'
import SecurityScanner from './pages/SecurityScanner'
import TestGenerator from './pages/TestGenerator'
import Pipelines from './pages/Pipelines'
import DeploymentAnalyzer from './pages/DeploymentAnalyzer'


function ModulePage({
  title
}: {
  title: string
}) {

  return (

    <div className="activity-panel module-page">

      <Construction size={48} />

      <h1>{title}</h1>

      <p>
        This module is ready for backend integration.
      </p>

      <Link
        to="/"
        className="primary-button"
      >
        Back to Dashboard
      </Link>

    </div>

  )

}


export default function App() {

  return (

    <BrowserRouter>

      <Routes>

        <Route element={<DashboardLayout />}>

          <Route
            index
            element={<Dashboard />}
          />

          <Route
            path="repositories"
            element={<Repositories />}
          />

          <Route
            path="review"
            element={<CodeReview />}
          />

          <Route
            path="bugs"
            element={<BugDetection />}
          />

          <Route
            path="security"
            element={<SecurityScanner />}
          />

          <Route
            path="tests"
            element={<TestGenerator />}
          />

          <Route
            path="pipelines"
            element={<Pipelines />}
          />

          <Route
            path="deployment"
            element={<DeploymentAnalyzer />}
          />

          <Route
            path="documentation"
            element={
              <ModulePage title="Documentation Generator" />
            }
          />

          <Route
            path="assistant"
            element={
              <ModulePage title="Developer Assistant" />
            }
          />

          <Route
            path="history"
            element={
              <ModulePage title="Review History" />
            }
          />

          <Route
            path="settings"
            element={
              <ModulePage title="Settings" />
            }
          />

          <Route
            path="*"
            element={
              <ModulePage title="404 - Page Not Found" />
            }
          />

        </Route>

      </Routes>

    </BrowserRouter>

  )

}