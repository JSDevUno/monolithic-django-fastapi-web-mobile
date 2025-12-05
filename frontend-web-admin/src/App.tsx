import { useState, useEffect } from 'react';
import { AdminLogin } from './components/AdminLogin';
import { AdminDashboardComplete } from './components/AdminDashboardComplete';
import { adminApi } from './services/api';
import { ThemeProvider } from './contexts/ThemeContext';

type View = 'login' | 'dashboard';

function App() {
  const [view, setView] = useState<View>('login');

  useEffect(() => {
    if (adminApi.isAuthenticated()) {
      setView('dashboard');
    }
  }, []);

  return (
    <ThemeProvider>
      <div className="min-h-screen w-full">
        {view === 'login' && (
          <AdminLogin onLoginSuccess={() => setView('dashboard')} />
        )}
        
        {view === 'dashboard' && (
          <AdminDashboardComplete onLogout={() => setView('login')} />
        )}
      </div>
    </ThemeProvider>
  );
}

export default App;
