import { BrowserRouter, Routes, Route } from 'react-router-dom';
import { Sidebar } from './components/Sidebar';
import { ToastContainer } from './components/Toast';
import Dashboard from './pages/Dashboard';
import Books from './pages/Books';
import Members from './pages/Members';
import MemberPortal from './pages/MemberPortal';
import Loans from './pages/Loans';

export default function App() {
  return (
    <BrowserRouter>
      <ToastContainer />
      <div className="app-layout">
        <Sidebar />
        <main className="main-content">
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/books" element={<Books />} />
            <Route path="/members" element={<Members />} />
            <Route path="/members/:id" element={<MemberPortal />} />
            <Route path="/loans" element={<Loans />} />
          </Routes>
        </main>
      </div>
    </BrowserRouter>
  );
}
