import { useEffect, useState } from 'react';
import { adminApi } from '../services/api';
import type { User } from '../services/api';

interface AdminDashboardProps {
  onLogout: () => void;
}

export function AdminDashboard({ onLogout }: AdminDashboardProps) {
  const [user, setUser] = useState<User | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    loadProfile();
  }, []);

  const loadProfile = async () => {
    try {
      const profile = await adminApi.getProfile();
      setUser(profile);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to load profile');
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

  if (loading) {
    return (
      <div style={styles.container}>
        <div style={styles.loading}>Loading admin dashboard...</div>
      </div>
    );
  }

  if (error) {
    return (
      <div style={styles.container}>
        <div style={styles.error}>{error}</div>
        <button onClick={handleLogout} style={styles.button}>
          Back to Login
        </button>
      </div>
    );
  }

  return (
    <div style={styles.container}>
      <div style={styles.sidebar}>
        <div style={styles.sidebarHeader}>
          <h2 style={styles.sidebarTitle}>🎛️ Admin</h2>
        </div>
        <nav style={styles.nav}>
          <a href="#" style={styles.navItem}>📊 Dashboard</a>
          <a href="#" style={styles.navItem}>👥 Users</a>
          <a href="#" style={styles.navItem}>📈 Analytics</a>
          <a href="#" style={styles.navItem}>⚙️ Settings</a>
        </nav>
        <div style={styles.sidebarFooter}>
          <button onClick={handleLogout} style={styles.logoutButton}>
            🚪 Logout
          </button>
        </div>
      </div>

      <div style={styles.main}>
        <div style={styles.header}>
          <h1 style={styles.title}>Admin Dashboard</h1>
          <div style={styles.userInfo}>
            <span style={styles.userName}>{user?.first_name} {user?.last_name}</span>
            <span style={styles.userRole}>{user?.role}</span>
          </div>
        </div>

        <div style={styles.successBanner}>
          <h2 style={styles.successTitle}>✅ Admin Dashboard Working!</h2>
          <p style={styles.successText}>
            Both user and admin frontends are operational!
          </p>
        </div>

        <div style={styles.grid}>
          <div style={styles.card}>
            <div style={styles.cardIcon}>👥</div>
            <div style={styles.cardContent}>
              <h3 style={styles.cardTitle}>Total Users</h3>
              <p style={styles.cardValue}>--</p>
              <p style={styles.cardSubtext}>Manage all users</p>
            </div>
          </div>

          <div style={styles.card}>
            <div style={styles.cardIcon}>📊</div>
            <div style={styles.cardContent}>
              <h3 style={styles.cardTitle}>API Requests</h3>
              <p style={styles.cardValue}>--</p>
              <p style={styles.cardSubtext}>Last 24 hours</p>
            </div>
          </div>

          <div style={styles.card}>
            <div style={styles.cardIcon}>🔐</div>
            <div style={styles.cardContent}>
              <h3 style={styles.cardTitle}>Active Sessions</h3>
              <p style={styles.cardValue}>--</p>
              <p style={styles.cardSubtext}>Currently online</p>
            </div>
          </div>

          <div style={styles.card}>
            <div style={styles.cardIcon}>⚡</div>
            <div style={styles.cardContent}>
              <h3 style={styles.cardTitle}>System Status</h3>
              <p style={styles.cardValue}>✅ Healthy</p>
              <p style={styles.cardSubtext}>All systems operational</p>
            </div>
          </div>
        </div>

        {user && (
          <div style={styles.profileCard}>
            <h3 style={styles.sectionTitle}>Admin Profile</h3>
            <div style={styles.profileGrid}>
              <div style={styles.profileItem}>
                <span style={styles.profileLabel}>Email:</span>
                <span style={styles.profileValue}>{user.email}</span>
              </div>
              <div style={styles.profileItem}>
                <span style={styles.profileLabel}>Username:</span>
                <span style={styles.profileValue}>{user.username}</span>
              </div>
              <div style={styles.profileItem}>
                <span style={styles.profileLabel}>Role:</span>
                <span style={{...styles.badge, ...styles.roleBadge}}>{user.role}</span>
              </div>
              <div style={styles.profileItem}>
                <span style={styles.profileLabel}>Staff:</span>
                <span style={{...styles.badge, ...styles.staffBadge}}>
                  {user.is_staff ? 'Yes' : 'No'}
                </span>
              </div>
            </div>
          </div>
        )}

        <div style={styles.infoCard}>
          <h3 style={styles.sectionTitle}>🎉 Multi-Frontend System</h3>
          <div style={styles.infoGrid}>
            <div style={styles.infoItem}>
              <strong>User Frontend:</strong> http://localhost:3001
            </div>
            <div style={styles.infoItem}>
              <strong>Admin Frontend:</strong> http://localhost:3002 (You are here!)
            </div>
            <div style={styles.infoItem}>
              <strong>Backend API:</strong> http://localhost:8000
            </div>
            <div style={styles.infoItem}>
              <strong>Django Admin:</strong> http://localhost:8000/admin
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

const styles = {
  container: {
    display: 'flex',
    minHeight: '100vh',
    background: '#f8fafc',
  },
  sidebar: {
    width: '250px',
    background: 'linear-gradient(180deg, #1e3a8a 0%, #1e40af 100%)',
    color: 'white',
    display: 'flex',
    flexDirection: 'column' as const,
    padding: '1.5rem',
  },
  sidebarHeader: {
    marginBottom: '2rem',
  },
  sidebarTitle: {
    fontSize: '1.5rem',
    fontWeight: 'bold',
    margin: 0,
  },
  nav: {
    display: 'flex',
    flexDirection: 'column' as const,
    gap: '0.5rem',
    flex: 1,
  },
  navItem: {
    padding: '0.75rem 1rem',
    borderRadius: '6px',
    color: 'white',
    textDecoration: 'none',
    transition: 'background 0.2s',
    cursor: 'pointer',
  },
  sidebarFooter: {
    marginTop: 'auto',
  },
  logoutButton: {
    width: '100%',
    padding: '0.75rem',
    background: 'rgba(255, 255, 255, 0.1)',
    color: 'white',
    border: '1px solid rgba(255, 255, 255, 0.2)',
    borderRadius: '6px',
    cursor: 'pointer',
    fontSize: '0.875rem',
    fontWeight: '500',
  },
  main: {
    flex: 1,
    padding: '2rem',
    overflowY: 'auto' as const,
  },
  header: {
    display: 'flex',
    justifyContent: 'space-between',
    alignItems: 'center',
    marginBottom: '2rem',
  },
  title: {
    fontSize: '2rem',
    fontWeight: 'bold',
    color: '#1e293b',
    margin: 0,
  },
  userInfo: {
    display: 'flex',
    flexDirection: 'column' as const,
    alignItems: 'flex-end',
    gap: '0.25rem',
  },
  userName: {
    fontSize: '0.875rem',
    fontWeight: '600',
    color: '#1e293b',
  },
  userRole: {
    fontSize: '0.75rem',
    color: '#64748b',
  },
  loading: {
    textAlign: 'center' as const,
    padding: '3rem',
    fontSize: '1.125rem',
    color: '#64748b',
  },
  error: {
    background: '#fee2e2',
    color: '#dc2626',
    padding: '1rem',
    borderRadius: '6px',
    marginBottom: '1rem',
  },
  button: {
    background: '#3b82f6',
    color: 'white',
    padding: '0.75rem 1.5rem',
    borderRadius: '6px',
    border: 'none',
    cursor: 'pointer',
  },
  successBanner: {
    background: 'linear-gradient(135deg, #10b981 0%, #059669 100%)',
    color: 'white',
    padding: '1.5rem',
    borderRadius: '8px',
    marginBottom: '2rem',
    textAlign: 'center' as const,
  },
  successTitle: {
    fontSize: '1.5rem',
    fontWeight: 'bold',
    margin: '0 0 0.5rem 0',
  },
  successText: {
    fontSize: '1rem',
    margin: 0,
    opacity: 0.9,
  },
  grid: {
    display: 'grid',
    gridTemplateColumns: 'repeat(auto-fit, minmax(250px, 1fr))',
    gap: '1.5rem',
    marginBottom: '2rem',
  },
  card: {
    background: 'white',
    padding: '1.5rem',
    borderRadius: '8px',
    boxShadow: '0 1px 3px rgba(0, 0, 0, 0.1)',
    display: 'flex',
    gap: '1rem',
  },
  cardIcon: {
    fontSize: '2rem',
  },
  cardContent: {
    flex: 1,
  },
  cardTitle: {
    fontSize: '0.875rem',
    color: '#64748b',
    margin: '0 0 0.5rem 0',
    fontWeight: '500',
  },
  cardValue: {
    fontSize: '1.5rem',
    fontWeight: 'bold',
    color: '#1e293b',
    margin: '0 0 0.25rem 0',
  },
  cardSubtext: {
    fontSize: '0.75rem',
    color: '#94a3b8',
    margin: 0,
  },
  profileCard: {
    background: 'white',
    padding: '1.5rem',
    borderRadius: '8px',
    boxShadow: '0 1px 3px rgba(0, 0, 0, 0.1)',
    marginBottom: '2rem',
  },
  sectionTitle: {
    fontSize: '1.125rem',
    fontWeight: 'bold',
    color: '#1e293b',
    marginBottom: '1rem',
  },
  profileGrid: {
    display: 'grid',
    gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))',
    gap: '1rem',
  },
  profileItem: {
    display: 'flex',
    flexDirection: 'column' as const,
    gap: '0.25rem',
  },
  profileLabel: {
    fontSize: '0.75rem',
    fontWeight: '600',
    color: '#64748b',
    textTransform: 'uppercase' as const,
  },
  profileValue: {
    fontSize: '0.875rem',
    color: '#1e293b',
  },
  badge: {
    display: 'inline-block',
    padding: '0.25rem 0.75rem',
    borderRadius: '9999px',
    fontSize: '0.75rem',
    fontWeight: '500',
    width: 'fit-content',
  },
  roleBadge: {
    background: '#dbeafe',
    color: '#1e40af',
  },
  staffBadge: {
    background: '#dcfce7',
    color: '#166534',
  },
  infoCard: {
    background: 'white',
    padding: '1.5rem',
    borderRadius: '8px',
    boxShadow: '0 1px 3px rgba(0, 0, 0, 0.1)',
  },
  infoGrid: {
    display: 'grid',
    gap: '0.75rem',
  },
  infoItem: {
    fontSize: '0.875rem',
    color: '#475569',
  },
};
