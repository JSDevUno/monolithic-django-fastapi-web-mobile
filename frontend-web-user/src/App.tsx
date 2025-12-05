import { useState, useEffect } from 'react';
import { Login } from './components/Login';
import { Register } from './components/Register';
import { Dashboard } from './components/Dashboard';
import { api } from './services/api';
import { ThemeProvider } from './contexts/ThemeContext';

type View = 'login' | 'register' | 'dashboard';

function App() {
  const [view, setView] = useState<View>('login');

  useEffect(() => {
    if (api.isAuthenticated()) {
      setView('dashboard');
    }
  }, []);

  return (
    <ThemeProvider>
      <div className="min-h-screen w-full">
        {view === 'login' && (
          <Login
            onLoginSuccess={() => setView('dashboard')}
            onSwitchToRegister={() => setView('register')}
          />
        )}
        
        {view === 'register' && (
          <Register
            onRegisterSuccess={() => setView('login')}
            onSwitchToLogin={() => setView('login')}
          />
        )}
        
        {view === 'dashboard' && (
          <Dashboard onLogout={() => setView('login')} />
        )}
      </div>
    </ThemeProvider>
  );
}

export default App;
