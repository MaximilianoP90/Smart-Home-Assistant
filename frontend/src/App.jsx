import React, { useState, useEffect } from 'react';
import { Routes, Route, Link, useLocation } from 'react-router-dom';
import { useQueryClient } from '@tanstack/react-query';
import { Home, Server, LogOut } from 'lucide-react';
import Login from './components/Login';
import Dashboard from './pages/Dashboard';
import Devices from './pages/Devices';

function App() {
  const [isAuthenticated, setIsAuthenticated] = useState(!!localStorage.getItem('access_token'));
  const queryClient = useQueryClient();
  const location = useLocation();

  const handleLogout = () => {
    localStorage.removeItem('access_token');
    setIsAuthenticated(false);
    queryClient.clear();
  };

  useEffect(() => {
    if (!isAuthenticated) return;

    const ws = new WebSocket("ws://localhost:8000/ws");
    
    ws.onmessage = (event) => {
      try {
        const data = JSON.parse(event.data);
        if (data.type === "STATE_UPDATE") {
          queryClient.setQueryData(['devices'], (oldData) => {
            if (!oldData) return [];
            return oldData.map(device => 
              device.id === data.device_id ? { ...device, state: data.state } : device
            );
          });
        }
      } catch (err) {
        console.error("Error parsing WS message:", err);
      }
    };

    return () => ws.close();
  }, [queryClient, isAuthenticated]);

  if (!isAuthenticated) {
    return <Login onLoginSuccess={() => setIsAuthenticated(true)} />;
  }

  const NavItem = ({ to, icon: Icon, label }) => {
    const isActive = location.pathname === to;
    return (
      <Link 
        to={to} 
        className={`flex items-center px-4 py-3 rounded-xl transition-all mb-2 cursor-pointer
          ${isActive 
            ? 'bg-indigo-600/20 text-indigo-400 border border-indigo-500/30 shadow-sm' 
            : 'text-gray-400 hover:bg-gray-800/50 hover:text-gray-200'
          }`}
      >
        <Icon size={20} className="mr-3" />
        <span className="font-medium text-sm">{label}</span>
      </Link>
    );
  };

  return (
    <div className="min-h-screen bg-[#0f111a] text-white flex font-sans overflow-hidden">
      {/* Sidebar Navigation */}
      <aside className="w-64 border-r border-gray-800/60 bg-[#141620]/80 backdrop-blur-3xl flex flex-col p-6 z-10 shrink-0">
        <div className="mb-10 mt-2">
          <h1 className="text-2xl font-extrabold tracking-tight bg-clip-text text-transparent bg-gradient-to-r from-indigo-400 to-purple-400">
            Orchestrator
          </h1>
          <p className="text-xs text-gray-500 mt-1 uppercase tracking-widest font-semibold">Smart Home</p>
        </div>

        <nav className="flex-1">
          <NavItem to="/" icon={Home} label="Dashboard" />
          <NavItem to="/devices" icon={Server} label="Devices" />
        </nav>

        <div className="pt-6 border-t border-gray-800/60">
          <button 
            onClick={handleLogout}
            className="flex items-center w-full px-4 py-3 text-red-400 hover:bg-red-500/10 rounded-xl transition-all cursor-pointer"
          >
            <LogOut size={20} className="mr-3 opacity-80" />
            <span className="font-medium text-sm">Logout</span>
          </button>
        </div>
      </aside>
      
      {/* Main Content Area */}
      <main className="flex-1 max-h-screen overflow-y-auto p-10 relative z-0">
        <div className="max-w-6xl mx-auto">
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/devices" element={<Devices />} />
          </Routes>
        </div>
      </main>

      {/* Decorative Background Elements */}
      <div className="fixed top-0 left-0 w-full h-full pointer-events-none z-[-10] overflow-hidden">
        <div className="absolute top-[-20%] left-[20%] w-[40%] h-[40%] bg-indigo-600/10 blur-[120px] rounded-full mix-blend-screen" />
        <div className="absolute bottom-[-10%] right-[-10%] w-[50%] h-[50%] bg-purple-600/10 blur-[150px] rounded-full mix-blend-screen" />
      </div>
    </div>
  );
}

export default App;
