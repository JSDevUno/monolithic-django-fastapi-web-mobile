import { useEffect, useState } from 'react';
import { adminApi } from '../services/api';
import type { User } from '../services/api';
import { IDReview } from './IDReview';
import { useTheme } from '../contexts/ThemeContext';
import { Shield, LayoutDashboard, Users, CreditCard, Settings, Moon, Sun, LogOut, CheckCircle, BarChart3, Trash2, Heart, Calendar, RefreshCw, XCircle } from 'lucide-react';

interface AdminDashboardProps {
  onLogout: () => void;
}

type View = 'dashboard' | 'users' | 'analytics' | 'settings' | 'verifications';

export function AdminDashboardComplete({ onLogout }: AdminDashboardProps) {
  const [currentView, setCurrentView] = useState<View>('dashboard');
  const [user, setUser] = useState<User | null>(null);
  const [users, setUsers] = useState<User[]>([]);
  const [stats, setStats] = useState<any>(null);
  const [analytics, setAnalytics] = useState<any>(null);
  const [pendingVerifications, setPendingVerifications] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [showUnverifyModal, setShowUnverifyModal] = useState(false);
  const [selectedUserId, setSelectedUserId] = useState<string | null>(null);
  const [showDeleteModal, setShowDeleteModal] = useState(false);
  const [unverifyReason, setUnverifyReason] = useState('');
  const [notification, setNotification] = useState<{ message: string; type: 'success' | 'error' } | null>(null);
  const { theme, toggleTheme } = useTheme();

  useEffect(() => {
    loadAllData();
    
    // Poll for updates every 10 seconds (less frequent for dashboard)
    const interval = setInterval(() => {
      loadAllData();
    }, 10000);
    
    return () => clearInterval(interval);
  }, []);

  const loadAllData = async () => {
    try {
      const [profileData, usersData, statsData, analyticsData, verificationsData] = await Promise.all([
        adminApi.getProfile(),
        adminApi.getUsers(),
        adminApi.getStats(),
        adminApi.getAnalytics(),
        adminApi.getPendingVerifications(),
      ]);
      
      setUser(profileData);
      setUsers(usersData);
      setStats(statsData);
      setAnalytics(analyticsData);
      setPendingVerifications(verificationsData);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to load data');
    } finally {
      setLoading(false);
    }
  };

  const handleLogout = async () => {
    try {
      await adminApi.logout();
      onLogout();
    } catch (err) {
      console.error('Logout error:', err);
      onLogout();
    }
  };

  const handleDeleteUser = (userId: string) => {
    setSelectedUserId(userId);
    setShowDeleteModal(true);
  };

  const confirmDelete = async () => {
    if (!selectedUserId) return;
    
    try {
      await adminApi.deleteUser(selectedUserId);
      setUsers(users.filter(u => u.id !== selectedUserId));
      setShowDeleteModal(false);
      setSelectedUserId(null);
      setNotification({ message: 'User deleted successfully', type: 'success' });
      setTimeout(() => setNotification(null), 3000);
      await loadAllData();
    } catch (err) {
      setNotification({ message: 'Failed to delete user', type: 'error' });
      setTimeout(() => setNotification(null), 3000);
    }
  };

  const handleToggleActive = async (userId: string, currentStatus: boolean) => {
    try {
      await adminApi.updateUser(userId, { is_active: !currentStatus });
      setNotification({ message: `User ${!currentStatus ? 'activated' : 'deactivated'} successfully`, type: 'success' });
      setTimeout(() => setNotification(null), 3000);
      await loadAllData();
    } catch (err) {
      setNotification({ message: 'Failed to update user', type: 'error' });
      setTimeout(() => setNotification(null), 3000);
    }
  };

  const handleUnverifyUser = async (userId: string) => {
    setSelectedUserId(userId);
    setShowUnverifyModal(true);
  };

  const confirmUnverify = async () => {
    if (!selectedUserId || !unverifyReason.trim()) return;
    
    try {
      setError(''); // Clear any previous errors
      await adminApi.unverifyUser(selectedUserId, unverifyReason);
      setShowUnverifyModal(false);
      setSelectedUserId(null);
      setUnverifyReason('');
      setNotification({ message: 'User verification reset successfully', type: 'success' });
      setTimeout(() => setNotification(null), 3000);
      await loadAllData();
    } catch (err) {
      console.error('Failed to unverify user:', err);
      const errorMessage = err instanceof Error ? err.message : 'Failed to unverify user';
      setError(errorMessage);
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-white dark:bg-black flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-black dark:border-white mx-auto mb-4"></div>
          <p className="text-gray-600 dark:text-gray-400">Loading admin dashboard...</p>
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

  return (
    <div className="h-screen bg-white dark:bg-black flex overflow-hidden">
      {/* Sidebar - Fixed */}
      <aside className="w-64 bg-gray-50 dark:bg-gray-950 border-r border-gray-200 dark:border-gray-800 flex flex-col flex-shrink-0">
        <div className="p-6 border-b border-gray-200 dark:border-gray-800">
          <div className="flex items-center gap-2">
            <Shield size={24} className="text-blue-600 dark:text-blue-400" />
            <h2 className="text-xl font-bold text-black dark:text-white">Admin</h2>
          </div>
        </div>
        
        <nav className="flex-1 p-4 space-y-1">
          <button
            onClick={() => setCurrentView('dashboard')}
            className={`w-full text-left px-4 py-2 rounded-lg transition-colors flex items-center gap-2 ${
              currentView === 'dashboard'
                ? 'bg-black dark:bg-white text-white dark:text-black'
                : 'text-gray-700 dark:text-gray-300 hover:bg-gray-100 dark:hover:bg-gray-900'
            }`}
          >
            <LayoutDashboard size={18} />
            Dashboard
          </button>
          <button
            onClick={() => setCurrentView('users')}
            className={`w-full text-left px-4 py-2 rounded-lg transition-colors flex items-center gap-2 ${
              currentView === 'users'
                ? 'bg-black dark:bg-white text-white dark:text-black'
                : 'text-gray-700 dark:text-gray-300 hover:bg-gray-100 dark:hover:bg-gray-900'
            }`}
          >
            <Users size={18} />
            Users ({users.length})
          </button>
          <button
            onClick={() => setCurrentView('verifications')}
            className={`w-full text-left px-4 py-2 rounded-lg transition-colors flex items-center gap-2 ${
              currentView === 'verifications'
                ? 'bg-black dark:bg-white text-white dark:text-black'
                : 'text-gray-700 dark:text-gray-300 hover:bg-gray-100 dark:hover:bg-gray-900'
            }`}
          >
            <CreditCard size={18} />
            ID Review ({pendingVerifications.length})
          </button>
          <button
            onClick={() => setCurrentView('analytics')}
            className={`w-full text-left px-4 py-2 rounded-lg transition-colors flex items-center gap-2 ${
              currentView === 'analytics'
                ? 'bg-black dark:bg-white text-white dark:text-black'
                : 'text-gray-700 dark:text-gray-300 hover:bg-gray-100 dark:hover:bg-gray-900'
            }`}
          >
            <BarChart3 size={18} />
            Analytics
          </button>
          <button
            onClick={() => setCurrentView('settings')}
            className={`w-full text-left px-4 py-2 rounded-lg transition-colors flex items-center gap-2 ${
              currentView === 'settings'
                ? 'bg-black dark:bg-white text-white dark:text-black'
                : 'text-gray-700 dark:text-gray-300 hover:bg-gray-100 dark:hover:bg-gray-900'
            }`}
          >
            <Settings size={18} />
            Settings
          </button>
        </nav>

        <div className="p-4 border-t border-gray-200 dark:border-gray-800 space-y-3">
          <div className="px-4 py-3 bg-gray-100 dark:bg-gray-900 rounded-lg">
            <p className="text-sm font-medium text-black dark:text-white">
              {user?.first_name} {user?.last_name}
            </p>
            <p className="text-xs text-gray-600 dark:text-gray-400">{user?.role}</p>
          </div>
          <button
            onClick={toggleTheme}
            className="w-full px-4 py-2 border border-gray-300 dark:border-gray-700 text-black dark:text-white rounded-lg hover:bg-gray-100 dark:hover:bg-gray-900 transition-colors text-sm flex items-center justify-center gap-2"
          >
            {theme === 'light' ? <><Moon size={16} /> Dark Mode</> : <><Sun size={16} /> Light Mode</>}
          </button>
          <button
            onClick={handleLogout}
            className="w-full px-4 py-2 border border-gray-300 dark:border-gray-700 text-black dark:text-white rounded-lg hover:bg-gray-100 dark:hover:bg-gray-900 transition-colors text-sm flex items-center justify-center gap-2"
          >
            <LogOut size={16} />
            Logout
          </button>
        </div>
      </aside>

      {/* Main Content */}
      <main className="flex-1 overflow-auto">
        <div className="max-w-7xl mx-auto p-8">
          {/* Dashboard View */}
          {currentView === 'dashboard' && (
            <div>
              <h1 className="text-3xl font-bold text-black dark:text-white mb-8">Dashboard Overview</h1>

              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
                <div className="bg-white dark:bg-black border border-gray-200 dark:border-gray-800 rounded-xl p-6">
                  <Users size={32} className="text-blue-600 dark:text-blue-400 mb-2" />
                  <h3 className="text-sm font-medium text-gray-600 dark:text-gray-400 mb-1">Total Users</h3>
                  <p className="text-3xl font-bold text-black dark:text-white">{stats?.total_users || 0}</p>
                  <p className="text-xs text-gray-500 dark:text-gray-500 mt-1">All registered users</p>
                </div>

                <div className="bg-white dark:bg-black border border-gray-200 dark:border-gray-800 rounded-xl p-6">
                  <CheckCircle size={32} className="text-green-600 dark:text-green-400 mb-2" />
                  <h3 className="text-sm font-medium text-gray-600 dark:text-gray-400 mb-1">Active Users</h3>
                  <p className="text-3xl font-bold text-black dark:text-white">{stats?.active_users || 0}</p>
                  <p className="text-xs text-gray-500 dark:text-gray-500 mt-1">Currently active</p>
                </div>

                <div className="bg-white dark:bg-black border border-gray-200 dark:border-gray-800 rounded-xl p-6">
                  <Calendar size={32} className="text-orange-600 dark:text-orange-400 mb-2" />
                  <h3 className="text-sm font-medium text-gray-600 dark:text-gray-400 mb-1">New Today</h3>
                  <p className="text-3xl font-bold text-black dark:text-white">{stats?.new_users_today || 0}</p>
                  <p className="text-xs text-gray-500 dark:text-gray-500 mt-1">Registered today</p>
                </div>

                <div className="bg-white dark:bg-black border border-gray-200 dark:border-gray-800 rounded-xl p-6">
                  <BarChart3 size={32} className="text-purple-600 dark:text-purple-400 mb-2" />
                  <h3 className="text-sm font-medium text-gray-600 dark:text-gray-400 mb-1">This Week</h3>
                  <p className="text-3xl font-bold text-black dark:text-white">{stats?.new_users_this_week || 0}</p>
                  <p className="text-xs text-gray-500 dark:text-gray-500 mt-1">Last 7 days</p>
                </div>
              </div>

              <div className="bg-white dark:bg-black border border-gray-200 dark:border-gray-800 rounded-xl p-6">
                <h2 className="text-lg font-semibold text-black dark:text-white mb-4">Recent Users</h2>
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                  {users.slice(0, 6).map(u => (
                    <div key={u.id} className="bg-gray-50 dark:bg-gray-950 border border-gray-200 dark:border-gray-800 rounded-lg p-4">
                      <div className="flex justify-between items-start mb-2">
                        <p className="font-medium text-black dark:text-white">{u.first_name} {u.last_name}</p>
                        <span className={`px-2 py-0.5 rounded-full text-xs font-medium ${
                          u.is_active
                            ? 'bg-green-100 dark:bg-green-900 text-green-800 dark:text-green-200'
                            : 'bg-red-100 dark:bg-red-900 text-red-800 dark:text-red-200'
                        }`}>
                          {u.is_active ? 'Active' : 'Inactive'}
                        </span>
                      </div>
                      <p className="text-sm text-gray-600 dark:text-gray-400">{u.email}</p>
                      <p className="text-xs text-gray-500 dark:text-gray-500 mt-1">{u.role}</p>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          )}

          {/* Users View */}
          {currentView === 'users' && (
            <div>
              <div className="flex justify-between items-center mb-8">
                <h1 className="text-3xl font-bold text-black dark:text-white">User Management</h1>
                <button
                  onClick={loadAllData}
                  className="px-4 py-2 bg-black dark:bg-white text-white dark:text-black rounded-lg font-medium hover:opacity-80 transition-opacity flex items-center gap-2"
                >
                  <RefreshCw size={16} />
                  Refresh
                </button>
              </div>

              <div className="bg-white dark:bg-black border border-gray-200 dark:border-gray-800 rounded-xl overflow-hidden">
                <div className="overflow-x-auto">
                  <table className="w-full">
                    <thead className="bg-gray-50 dark:bg-gray-950 border-b border-gray-200 dark:border-gray-800">
                      <tr>
                        <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400 uppercase tracking-wider">Email</th>
                        <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400 uppercase tracking-wider">Username</th>
                        <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400 uppercase tracking-wider">Name</th>
                        <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400 uppercase tracking-wider">Role</th>
                        <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400 uppercase tracking-wider">Status</th>
                        <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400 uppercase tracking-wider">ID Verified</th>
                        <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400 uppercase tracking-wider">Actions</th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-gray-200 dark:divide-gray-800">
                      {users.map(u => (
                        <tr key={u.id} className="hover:bg-gray-50 dark:hover:bg-gray-950">
                          <td className="px-6 py-4 text-sm text-gray-900 dark:text-gray-100">{u.email}</td>
                          <td className="px-6 py-4 text-sm text-gray-900 dark:text-gray-100">{u.username}</td>
                          <td className="px-6 py-4 text-sm text-gray-900 dark:text-gray-100">{u.first_name} {u.last_name}</td>
                          <td className="px-6 py-4">
                            <span className="px-2 py-1 rounded-full text-xs font-medium bg-blue-100 dark:bg-blue-900 text-blue-800 dark:text-blue-200">
                              {u.role}
                            </span>
                          </td>
                          <td className="px-6 py-4">
                            <span className={`px-2 py-1 rounded-full text-xs font-medium ${
                              u.is_active
                                ? 'bg-green-100 dark:bg-green-900 text-green-800 dark:text-green-200'
                                : 'bg-red-100 dark:bg-red-900 text-red-800 dark:text-red-200'
                            }`}>
                              {u.is_active ? 'Active' : 'Inactive'}
                            </span>
                          </td>
                          <td className="px-6 py-4">
                            <span className={`px-2 py-1 rounded-full text-xs font-medium ${
                              u.is_verified
                                ? 'bg-green-100 dark:bg-green-900 text-green-800 dark:text-green-200'
                                : 'bg-yellow-100 dark:bg-yellow-900 text-yellow-800 dark:text-yellow-200'
                            }`}>
                              {u.is_verified ? <><CheckCircle size={14} className="inline" /> Yes</> : 'No'}
                            </span>
                          </td>
                          <td className="px-6 py-4">
                            <div className="flex gap-2">
                              <button
                                onClick={() => handleToggleActive(u.id, u.is_active)}
                                className="p-2 hover:bg-gray-100 dark:hover:bg-gray-900 rounded transition-colors"
                                title={u.is_active ? 'Deactivate' : 'Activate'}
                              >
                                {u.is_active ? '🔒' : '🔓'}
                              </button>
                              {u.is_verified && (
                                <button
                                  onClick={() => handleUnverifyUser(u.id)}
                                  className="p-2 hover:bg-yellow-50 dark:hover:bg-yellow-950 rounded transition-colors text-yellow-600 dark:text-yellow-400"
                                  title="Unverify user"
                                >
                                  <XCircle size={16} />
                                </button>
                              )}
                              <button
                                onClick={() => handleDeleteUser(u.id)}
                                className="p-2 hover:bg-red-50 dark:hover:bg-red-950 rounded transition-colors text-red-600 dark:text-red-400"
                                title="Delete user"
                              >
                                <Trash2 size={16} />
                              </button>
                            </div>
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </div>
            </div>
          )}

          {/* ID Verifications View */}
          {currentView === 'verifications' && <IDReview />}

          {/* Analytics View */}
          {currentView === 'analytics' && analytics && (
            <div>
              <h1 className="text-3xl font-bold text-black dark:text-white mb-8">Analytics</h1>

              <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">
                <div className="bg-white dark:bg-black border border-gray-200 dark:border-gray-800 rounded-xl p-6">
                  <h2 className="text-lg font-semibold text-black dark:text-white mb-4">User Roles Distribution</h2>
                  <div className="space-y-3">
                    {analytics.user_roles.map((role: any) => (
                      <div key={role.role} className="flex justify-between items-center p-3 bg-gray-50 dark:bg-gray-950 rounded-lg">
                        <span className="font-medium text-black dark:text-white">{role.role}</span>
                        <span className="text-gray-600 dark:text-gray-400">{role.count} users</span>
                      </div>
                    ))}
                  </div>
                </div>

                <div className="bg-white dark:bg-black border border-gray-200 dark:border-gray-800 rounded-xl p-6">
                  <h2 className="text-lg font-semibold text-black dark:text-white mb-4">Active vs Inactive</h2>
                  <div className="grid grid-cols-2 gap-4">
                    <div className="text-center p-6 bg-green-50 dark:bg-green-950 rounded-lg">
                      <p className="text-sm text-green-700 dark:text-green-300 mb-2">Active</p>
                      <p className="text-3xl font-bold text-green-900 dark:text-green-100">{analytics.active_vs_inactive.active}</p>
                    </div>
                    <div className="text-center p-6 bg-red-50 dark:bg-red-950 rounded-lg">
                      <p className="text-sm text-red-700 dark:text-red-300 mb-2">Inactive</p>
                      <p className="text-3xl font-bold text-red-900 dark:text-red-100">{analytics.active_vs_inactive.inactive}</p>
                    </div>
                  </div>
                </div>
              </div>

              <div className="bg-white dark:bg-black border border-gray-200 dark:border-gray-800 rounded-xl p-6">
                <h2 className="text-lg font-semibold text-black dark:text-white mb-4">User Registrations (Last 30 Days)</h2>
                <div className="flex items-end justify-between h-64 gap-2">
                  {analytics.user_registrations.slice(-10).map((day: any) => (
                    <div key={day.date} className="flex-1 flex flex-col items-center gap-2">
                      <div
                        className="w-full bg-blue-500 rounded-t transition-all hover:bg-blue-600"
                        style={{ height: `${Math.max(day.count * 20, 5)}px` }}
                      ></div>
                      <p className="text-xs text-gray-600 dark:text-gray-400">{day.date.slice(5)}</p>
                      <p className="text-xs font-medium text-black dark:text-white">{day.count}</p>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          )}

          {/* Settings View */}
          {currentView === 'settings' && (
            <div>
              <h1 className="text-3xl font-bold text-black dark:text-white mb-8">Settings</h1>

              <div className="bg-white dark:bg-black border border-gray-200 dark:border-gray-800 rounded-xl p-6 mb-6">
                <h2 className="text-lg font-semibold text-black dark:text-white mb-4">System Information</h2>
                <div className="space-y-3">
                  <div className="flex justify-between p-3 bg-gray-50 dark:bg-gray-950 rounded-lg">
                    <span className="text-gray-600 dark:text-gray-400">Backend URL:</span>
                    <span className="font-medium text-black dark:text-white">http://localhost:8000</span>
                  </div>
                  <div className="flex justify-between p-3 bg-gray-50 dark:bg-gray-950 rounded-lg">
                    <span className="text-gray-600 dark:text-gray-400">API Version:</span>
                    <span className="font-medium text-black dark:text-white">v1</span>
                  </div>
                  <div className="flex justify-between p-3 bg-gray-50 dark:bg-gray-950 rounded-lg">
                    <span className="text-gray-600 dark:text-gray-400">Total Users:</span>
                    <span className="font-medium text-black dark:text-white">{stats?.total_users || 0}</span>
                  </div>
                  <div className="flex justify-between p-3 bg-gray-50 dark:bg-gray-950 rounded-lg">
                    <span className="text-gray-600 dark:text-gray-400">Admin User:</span>
                    <span className="font-medium text-black dark:text-white">{user?.email}</span>
                  </div>
                </div>
              </div>

              <div className="bg-white dark:bg-black border border-gray-200 dark:border-gray-800 rounded-xl p-6">
                <h2 className="text-lg font-semibold text-black dark:text-white mb-4">Quick Actions</h2>
                <div className="space-y-3">
                  <button
                    onClick={loadAllData}
                    className="w-full px-4 py-3 text-left bg-gray-50 dark:bg-gray-950 border border-gray-200 dark:border-gray-800 rounded-lg hover:bg-gray-100 dark:hover:bg-gray-900 transition-colors flex items-center gap-2"
                  >
                    <RefreshCw size={18} />
                    Refresh All Data
                  </button>
                  <button
                    onClick={() => window.open('http://localhost:8000/admin', '_blank')}
                    className="w-full px-4 py-3 text-left bg-gray-50 dark:bg-gray-950 border border-gray-200 dark:border-gray-800 rounded-lg hover:bg-gray-100 dark:hover:bg-gray-900 transition-colors"
                  >
                    🔗 Open Django Admin
                  </button>
                  <button
                    onClick={() => window.open('http://localhost:8000/health/', '_blank')}
                    className="w-full px-4 py-3 text-left bg-gray-50 dark:bg-gray-950 border border-gray-200 dark:border-gray-800 rounded-lg hover:bg-gray-100 dark:hover:bg-gray-900 transition-colors flex items-center gap-2"
                  >
                    <Heart size={18} className="text-red-500" />
                    Check Backend Health
                  </button>
                </div>
              </div>
            </div>
          )}
        </div>
      </main>

      {/* Notification Toast */}
      {notification && (
        <div className="fixed top-4 right-4 z-50 animate-fade-in">
          <div className={`px-6 py-4 rounded-lg shadow-lg border ${
            notification.type === 'success' 
              ? 'bg-green-50 dark:bg-green-900 border-green-200 dark:border-green-700 text-green-800 dark:text-green-200'
              : 'bg-red-50 dark:bg-red-900 border-red-200 dark:border-red-700 text-red-800 dark:text-red-200'
          }`}>
            {notification.message}
          </div>
        </div>
      )}

      {/* Delete Confirmation Modal */}
      {showDeleteModal && (
        <div 
          className="fixed inset-0 flex items-center justify-center z-50" 
          style={{ backgroundColor: 'rgba(0, 0, 0, 0.5)' }}
          onClick={() => {
            setShowDeleteModal(false);
            setSelectedUserId(null);
          }}
        >
          <div 
            className="bg-white dark:bg-gray-900 border border-gray-300 dark:border-gray-600 rounded-xl p-6 max-w-md w-full mx-4 shadow-2xl" 
            onClick={(e) => e.stopPropagation()}
          >
            <div className="flex items-center gap-3 mb-4">
              <div className="p-2 bg-red-100 dark:bg-red-900 rounded-full">
                <Trash2 size={24} className="text-red-600 dark:text-red-400" />
              </div>
              <h3 className="text-xl font-bold text-black dark:text-white">Delete User</h3>
            </div>
            <p className="text-gray-700 dark:text-gray-200 mb-6">
              Are you sure you want to delete this user? This action cannot be undone.
            </p>
            <div className="flex gap-3">
              <button
                onClick={(e) => {
                  e.stopPropagation();
                  setShowDeleteModal(false);
                  setSelectedUserId(null);
                }}
                className="flex-1 px-4 py-2 border border-gray-300 dark:border-gray-600 text-black dark:text-white rounded-lg font-medium hover:bg-gray-50 dark:hover:bg-gray-800 transition-colors"
              >
                Cancel
              </button>
              <button
                onClick={(e) => {
                  e.stopPropagation();
                  confirmDelete();
                }}
                className="flex-1 px-4 py-2 bg-red-500 text-white rounded-lg font-medium hover:bg-red-600 transition-colors"
              >
                Delete
              </button>
            </div>
          </div>
        </div>
      )}

      {/* Unverify Confirmation Modal */}
      {showUnverifyModal && (
        <div 
          className="fixed inset-0 flex items-center justify-center z-50" 
          style={{ backgroundColor: 'rgba(0, 0, 0, 0.5)' }}
          onClick={() => {
            setShowUnverifyModal(false);
            setError('');
          }}
        >
          <div 
            className="bg-white dark:bg-gray-900 border border-gray-300 dark:border-gray-600 rounded-xl p-6 max-w-md w-full mx-4 shadow-2xl" 
            onClick={(e) => e.stopPropagation()}
          >
            <div className="flex items-center gap-3 mb-4">
              <div className="p-2 bg-yellow-100 dark:bg-yellow-900 rounded-full">
                <XCircle size={24} className="text-yellow-600 dark:text-yellow-400" />
              </div>
              <h3 className="text-xl font-bold text-black dark:text-white">Unverify User</h3>
            </div>
            <p className="text-gray-700 dark:text-gray-200 mb-4">
              Please provide a reason for resetting this user's verification:
            </p>
            <textarea
              value={unverifyReason}
              onChange={(e) => setUnverifyReason(e.target.value)}
              placeholder="e.g., Suspicious activity, document expired, or verification needs to be redone"
              className="w-full px-4 py-3 border border-gray-300 dark:border-gray-600 rounded-lg bg-white dark:bg-gray-800 text-black dark:text-white placeholder-gray-400 dark:placeholder-gray-500 focus:outline-none focus:ring-2 focus:ring-yellow-500 mb-4"
              rows={3}
            />
            <p className="text-sm text-gray-600 dark:text-gray-400 mb-4">This will:</p>
            <ul className="list-disc list-inside text-gray-600 dark:text-gray-300 mb-6 space-y-1 text-sm">
              <li>Reset their verification status</li>
              <li>Remove their ID document</li>
              <li>Require them to upload a new ID</li>
            </ul>
            {error && (
              <div className="mb-4 p-3 bg-red-50 dark:bg-red-900 border border-red-200 dark:border-red-700 rounded-lg">
                <p className="text-sm text-red-600 dark:text-red-300">{error}</p>
              </div>
            )}
            <div className="flex gap-3">
              <button
                onClick={(e) => {
                  e.stopPropagation();
                  setShowUnverifyModal(false);
                  setUnverifyReason('');
                  setError('');
                }}
                className="flex-1 px-4 py-2 border border-gray-300 dark:border-gray-600 text-black dark:text-white rounded-lg font-medium hover:bg-gray-50 dark:hover:bg-gray-800 transition-colors"
              >
                Cancel
              </button>
              <button
                onClick={(e) => {
                  e.stopPropagation();
                  confirmUnverify();
                }}
                disabled={!unverifyReason.trim()}
                className="flex-1 px-4 py-2 bg-yellow-500 text-white rounded-lg font-medium hover:bg-yellow-600 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
              >
                Unverify
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
