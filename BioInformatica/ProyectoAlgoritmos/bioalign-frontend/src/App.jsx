import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import AlgorithmDemoPage from './pages/AlgorithmDemoPage'

function App() {
  return (
    <Router>
      <div className="min-h-screen bg-gradient-to-br from-slate-900 via-blue-900 to-slate-900">
        <Routes>
          <Route path="/" element={<AlgorithmDemoPage />} />
        </Routes>
      </div>
    </Router>
  )
}

export default App
