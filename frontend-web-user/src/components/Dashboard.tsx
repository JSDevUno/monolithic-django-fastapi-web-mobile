import { useEffect, useState } from 'react';
import { api } from '../services/api';
import type { User } from '../services/api';
import { IDVerification } from './IDVerification';
import { useTheme } from '../contexts/ThemeContext';
import { Moon, Sun, LogOut, CreditCard, X, CheckCircle, Clock, XCircle, AlertCircle, PartyPopper } from 'lucide-react';

interface DashboardProps {
  onLogout: () => void;
}

type View = 'dashboard' | 'verification';

export function Dashboard({ onLogout }: DashboardProps) {
  const [user, setUser] = useState<User | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [currentView, setCurrentView] = useState<View>('dashboard');
  const [verificationStatus, setVerificationStatus] = useState<any>(null);
  const { theme, toggleTheme } = useTheme();

  useEffect(() => {
    loadData();
    
    // Poll for updates every 5 seconds
    const interval = setInterval(() => {
      loadData();
    }, 5000);
    
    return () => clearInterval(interval);
  }, []);

  const loadData = async () => {
    try {
      const [profile, verificationData] = await Promise.all([
        api.getProfile(),
        api.getVerificationStatus()
      ]);
      setUser(profile);
      setVerificationStatus(verificationData);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to load data');
    } finally {
      setLoading(false);
    }
  };

  const handleLogout = async () => {
    try {
      await api.logout();
      onLogout();
    } catch (err) {
      console.error('Logout error:', err);
      onLogout();
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-white dark:bg-black flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-black dark:border-white mx-auto mb-4"></div>
          <p className="text-gray-600 dark:text-gray-400">Loading...</p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="min-h-screen bg-white dark:bg-black flex items-center justify-center p-4">
        <div className="w-full max-w-md">
          <div className="bg-red-50 dark:bg-red-950 border border-red-200 dark:border-red-800 rounded-xl p-6">
            <p className="text-red-600 dark:text-red-400 mb-4">{error}</p>
            <button
              onClick={handleLogout}
              className="w-full px-4 py-2 bg-black dark:bg-white text-white dark:text-black rounded-lg font-medium hover:opacity-80 transition-opacity"
            >
              Back to Login
            </button>
          </div>
        </div>
      </div>
    );
  }

  // Show ID Verification view
  if (currentView === 'verification') {
    return <IDVerification onBack={() => setCurrentView('dashboard')} />;
  }

  return (
    <div className="min-h-screen bg-white dark:bg-black">
      {/* Header */}
      <header className="border-b border-gray-200 dark:border-gray-800">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <h1 className="text-xl font-semibold text-black dark:text-white">
              Dashboard
            </h1>
            <div className="flex items-center gap-3">
              <button
                onClick={() => setCurrentView('verification')}
                className="px-4 py-2 bg-blue-500 text-white rounded-lg font-medium hover:bg-blue-600 transition-colors text-sm flex items-center gap-2"
              >
                <CreditCard size={16} />
                ID Verification
              </button>
              <button
                onClick={toggleTheme}
                className="p-2 rounded-lg hover:bg-gray-100 dark:hover:bg-gray-900 transition-colors text-black dark:text-white"
                aria-label="Toggle theme"
              >
                {theme === 'light' ? <Moon size={20} /> : <Sun size={20} />}
              </button>
              <button
                onClick={handleLogout}
                className="px-4 py-2 border border-gray-300 dark:border-gray-700 text-black dark:text-white rounded-lg font-medium hover:bg-gray-50 dark:hover:bg-gray-900 transition-colors text-sm flex items-center gap-2"
              >
                <LogOut size={16} />
                Logout
              </button>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Success Banner - Dismissible */}
        {!localStorage.getItem('hideSuccessBanner') && (
          <div className="bg-green-50 dark:bg-green-950 border border-green-200 dark:border-green-800 rounded-xl p-6 mb-6 relative">
            <button
              onClick={() => {
                localStorage.setItem('hideSuccessBanner', 'true');
                window.location.reload();
              }}
              className="absolute top-4 right-4 text-green-600 dark:text-green-400 hover:text-green-800 dark:hover:text-green-200"
            >
              <X size={20} />
            </button>
            <div className="flex items-center gap-3 mb-2">
              <PartyPopper size={24} className="text-green-600 dark:text-green-400" />
              <h2 className="text-lg font-semibold text-green-900 dark:text-green-100">
                Authentication Working!
              </h2>
            </div>
            <p className="text-green-700 dark:text-green-300">
              Your Django + FastAPI backend is fully operational!
            </p>
          </div>
        )}

        {/* Verification Status Banner */}
        {verificationStatus && !localStorage.getItem('hideVerificationBanner') && (
          <div className={`
            border rounded-xl p-6 mb-6 flex items-center gap-4 relative
            ${verificationStatus.status === 'approved'
              ? 'bg-green-50 dark:bg-green-950 border-green-200 dark:border-green-800'
              : verificationStatus.status === 'pending'
                ? 'bg-blue-50 dark:bg-blue-950 border-blue-200 dark:border-blue-800'
                : verificationStatus.status === 'rejected'
                  ? 'bg-red-50 dark:bg-red-950 border-red-200 dark:border-red-800'
                  : 'bg-yellow-50 dark:bg-yellow-950 border-yellow-200 dark:border-yellow-800'
            }
          `}>
            {/* Close button - only show for approved status */}
            {verificationStatus.status === 'approved' && (
              <button
                onClick={() => {
                  localStorage.setItem('hideVerificationBanner', 'true');
                  window.location.reload();
                }}
                className="absolute top-4 right-4 text-green-600 dark:text-green-400 hover:text-green-800 dark:hover:text-green-200"
              >
                <X size={20} />
              </button>
            )}
            <div>
              {verificationStatus.status === 'approved' ? <CheckCircle size={32} className="text-green-600 dark:text-green-400" /> :
                verificationStatus.status === 'pending' ? <Clock size={32} className="text-blue-600 dark:text-blue-400" /> :
                  verificationStatus.status === 'rejected' ? <XCircle size={32} className="text-red-600 dark:text-red-400" /> :
                    <AlertCircle size={32} className="text-yellow-600 dark:text-yellow-400" />}
            </div>
            <div className="flex-1">
              <h3 className={`font-semibold mb-1 ${verificationStatus.status === 'approved' ? 'text-green-900 dark:text-green-100' :
                  verificationStatus.status === 'pending' ? 'text-blue-900 dark:text-blue-100' :
                    verificationStatus.status === 'rejected' ? 'text-red-900 dark:text-red-100' :
                      'text-yellow-900 dark:text-yellow-100'
                }`}>
                {verificationStatus.status === 'approved' ? 'ID Verified' :
                  verificationStatus.status === 'pending' ? 'ID Under Review' :
                    verificationStatus.status === 'rejected' ? 'ID Verification Failed' :
                      'ID Verification Required'}
              </h3>
              <p className={`text-sm ${verificationStatus.status === 'approved' ? 'text-green-700 dark:text-green-300' :
                  verificationStatus.status === 'pending' ? 'text-blue-700 dark:text-blue-300' :
                    verificationStatus.status === 'rejected' ? 'text-red-700 dark:text-red-300' :
                      'text-yellow-700 dark:text-yellow-300'
                }`}>
                {verificationStatus.status === 'approved' ? 'Your identity has been verified!' :
                  verificationStatus.status === 'pending' ? 'Your ID is being reviewed by our team.' :
                    verificationStatus.status === 'rejected' ? `Rejected: ${verificationStatus.rejection_reason}` :
                      'Upload your ID to verify your account.'}
              </p>
            </div>
            {verificationStatus.status !== 'approved' && (
              <button
                onClick={() => setCurrentView('verification')}
                className="px-4 py-2 bg-blue-500 text-white rounded-lg font-medium hover:bg-blue-600 transition-colors text-sm whitespace-nowrap"
              >
                {verificationStatus.status === 'not_submitted' ? 'Upload ID' :
                  verificationStatus.status === 'rejected' ? 'Resubmit' : 'View Status'}
              </button>
            )}
          </div>
        )}

        {/* User Profile Card */}
        {user && (
          <div className="bg-white dark:bg-black border border-gray-200 dark:border-gray-800 rounded-xl p-6 mb-6">
            <h2 className="text-lg font-semibold text-black dark:text-white mb-4">
              User Profile
            </h2>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div>
                <p className="text-xs font-medium text-gray-500 dark:text-gray-400 uppercase tracking-wide mb-1">
                  Email
                </p>
                <p className="text-black dark:text-white">{user.email}</p>
              </div>
              <div>
                <p className="text-xs font-medium text-gray-500 dark:text-gray-400 uppercase tracking-wide mb-1">
                  Username
                </p>
                <p className="text-black dark:text-white">{user.username}</p>
              </div>
              <div>
                <p className="text-xs font-medium text-gray-500 dark:text-gray-400 uppercase tracking-wide mb-1">
                  Name
                </p>
                <p className="text-black dark:text-white">
                  {user.first_name} {user.last_name}
                </p>
              </div>
              <div>
                <p className="text-xs font-medium text-gray-500 dark:text-gray-400 uppercase tracking-wide mb-1">
                  Role
                </p>
                <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-blue-100 dark:bg-blue-900 text-blue-800 dark:text-blue-200">
                  {user.role}
                </span>
              </div>
              <div>
                <p className="text-xs font-medium text-gray-500 dark:text-gray-400 uppercase tracking-wide mb-1">
                  Status
                </p>
                <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${user.is_active
                    ? 'bg-green-100 dark:bg-green-900 text-green-800 dark:text-green-200'
                    : 'bg-red-100 dark:bg-red-900 text-red-800 dark:text-red-200'
                  }`}>
                  {user.is_active ? 'Active' : 'Inactive'}
                </span>
              </div>
              <div>
                <p className="text-xs font-medium text-gray-500 dark:text-gray-400 uppercase tracking-wide mb-1">
                  Verified
                </p>
                <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${user.is_verified
                    ? 'bg-green-100 dark:bg-green-900 text-green-800 dark:text-green-200'
                    : 'bg-yellow-100 dark:bg-yellow-900 text-yellow-800 dark:text-yellow-200'
                  }`}>
                  {user.is_verified ? 'Verified' : 'Not Verified'}
                </span>
              </div>
            </div>
          </div>
        )}

        {/* Features Card */}
        <div className="bg-white dark:bg-black border border-gray-200 dark:border-gray-800 rounded-xl p-6 mb-6">
          <h2 className="text-lg font-semibold text-black dark:text-white mb-4 flex items-center gap-2">
            <CheckCircle size={20} className="text-green-500" />
            Working Features
          </h2>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3">
            {[
              'User Registration',
              'User Login (JWT)',
              'Protected Routes',
              'Profile Retrieval',
              'Token Management',
              'User Logout',
              'ID Verification',
              'Dark Mode'
            ].map((feature) => (
              <div key={feature} className="flex items-center gap-2 text-sm text-gray-700 dark:text-gray-300">
                <CheckCircle size={16} className="text-green-500" />
                {feature}
              </div>
            ))}
          </div>
        </div>


      </main>
    </div>
  );
}
