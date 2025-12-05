import { useEffect, useState } from 'react';
import { adminApi } from '../services/api';
import { CreditCard, CheckCircle, XCircle, Calendar, Search } from 'lucide-react';

export function IDReview() {
  const [pending, setPending] = useState<any[]>([]);
  const [selectedImage, setSelectedImage] = useState<string | null>(null);
  const [selectedUser, setSelectedUser] = useState<any>(null);
  const [loading, setLoading] = useState(true);
  const [showRejectModal, setShowRejectModal] = useState(false);
  const [rejectReason, setRejectReason] = useState('');
  const [rejectUserId, setRejectUserId] = useState<string | null>(null);

  useEffect(() => {
    loadPending();
    
    // Poll for updates every 5 seconds
    const interval = setInterval(() => {
      loadPending();
    }, 5000);
    
    return () => clearInterval(interval);
  }, []);

  const loadPending = async () => {
    try {
      const data = await adminApi.getPendingVerifications();
      setPending(data);
    } catch (err) {
      console.error('Failed to load pending verifications:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleApprove = async (userId: string) => {
    try {
      await adminApi.verifyID(userId, 'approve');
      await loadPending();
      closeModal();
    } catch (err) {
      console.error('Failed to approve ID:', err);
    }
  };

  const handleReject = (userId: string) => {
    setRejectUserId(userId);
    setRejectReason('');
    setShowRejectModal(true);
  };

  const confirmReject = async () => {
    if (!rejectUserId || !rejectReason.trim()) return;
    
    try {
      await adminApi.verifyID(rejectUserId, 'reject', rejectReason);
      await loadPending();
      setShowRejectModal(false);
      setRejectReason('');
      setRejectUserId(null);
      closeModal();
    } catch (err) {
      console.error('Failed to reject ID:', err);
    }
  };

  const openImageModal = (imageUrl: string, user: any) => {
    setSelectedImage(imageUrl);
    setSelectedUser(user);
  };

  const closeModal = () => {
    setSelectedImage(null);
    setSelectedUser(null);
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center py-12">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-black dark:border-white mx-auto mb-4"></div>
          <p className="text-gray-600 dark:text-gray-400">Loading pending verifications...</p>
        </div>
      </div>
    );
  }

  return (
    <div>
      <div className="flex justify-between items-center mb-8">
        <div className="flex items-center gap-3">
          <CreditCard size={32} className="text-blue-600 dark:text-blue-400" />
          <h1 className="text-3xl font-bold text-black dark:text-white">ID Verification Review</h1>
        </div>
        <span className="px-4 py-2 bg-yellow-100 dark:bg-yellow-900 text-yellow-800 dark:text-yellow-200 rounded-full font-medium">
          {pending.length} pending
        </span>
      </div>

      {pending.length === 0 ? (
        <div className="bg-white dark:bg-black border border-gray-200 dark:border-gray-800 rounded-xl p-12 text-center">
          <div className="flex justify-center mb-4">
            <CheckCircle size={64} className="text-green-600 dark:text-green-400" />
          </div>
          <h2 className="text-2xl font-bold text-black dark:text-white mb-2">All caught up!</h2>
          <p className="text-gray-600 dark:text-gray-400">No pending ID verifications at the moment.</p>
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {pending.map(user => (
            <div key={user.id} className="bg-white dark:bg-black border border-gray-200 dark:border-gray-800 rounded-xl overflow-hidden hover:shadow-lg transition-shadow">
              <div className="p-6 border-b border-gray-200 dark:border-gray-800">
                <div className="flex justify-between items-start mb-3">
                  <div>
                    <h3 className="font-semibold text-black dark:text-white">{user.first_name} {user.last_name}</h3>
                    <p className="text-sm text-gray-600 dark:text-gray-400">{user.email}</p>
                    <p className="text-xs text-gray-500 dark:text-gray-500">@{user.username}</p>
                  </div>
                  <span className="px-2 py-1 bg-blue-100 dark:bg-blue-900 text-blue-800 dark:text-blue-200 rounded text-xs font-medium">
                    {user.id_document_type.replace('_', ' ').toUpperCase()}
                  </span>
                </div>
                <p className="text-xs text-gray-500 dark:text-gray-500 flex items-center gap-1">
                  <Calendar size={12} />
                  Submitted: {new Date(user.submitted_at).toLocaleDateString()}
                </p>
              </div>

              {user.id_document ? (
                <div 
                  className="relative group cursor-pointer" 
                  onClick={() => openImageModal(`http://localhost:8000${user.id_document}`, user)}
                  style={{ 
                    backgroundColor: '#f3f4f6',
                    padding: '8px',
                    height: '250px',
                    display: 'flex',
                    alignItems: 'center',
                    justifyContent: 'center'
                  }}
                >
                  <img
                    src={`http://localhost:8000${user.id_document}`}
                    alt="ID Document"
                    style={{ 
                      maxWidth: '100%',
                      maxHeight: '100%',
                      objectFit: 'contain',
                      display: 'block'
                    }}
                  />
                  <div className="absolute inset-0 bg-black bg-opacity-0 group-hover:bg-opacity-30 transition-all flex items-center justify-center pointer-events-none">
                    <span className="text-white opacity-0 group-hover:opacity-100 transition-opacity font-medium flex items-center gap-2 bg-black bg-opacity-50 px-3 py-2 rounded">
                      <Search size={20} />
                      Click to enlarge
                    </span>
                  </div>
                </div>
              ) : (
                <div className="p-4 text-center text-gray-500">No document uploaded</div>
              )}

              <div className="p-4 flex gap-2">
                <button
                  onClick={() => handleApprove(user.id)}
                  className="flex-1 px-4 py-2 bg-green-500 text-white rounded-lg font-medium hover:bg-green-600 transition-colors flex items-center justify-center gap-2"
                >
                  <CheckCircle size={16} />
                  Approve
                </button>
                <button
                  onClick={() => handleReject(user.id)}
                  className="flex-1 px-4 py-2 bg-red-500 text-white rounded-lg font-medium hover:bg-red-600 transition-colors flex items-center justify-center gap-2"
                >
                  <XCircle size={16} />
                  Reject
                </button>
              </div>
            </div>
          ))}
        </div>
      )}

      {/* Image Modal */}
      {selectedImage && selectedUser && (
        <div
          className="fixed inset-0 bg-black bg-opacity-80 flex items-center justify-center z-50 p-4"
          onClick={closeModal}
        >
          <div
            className="bg-white dark:bg-black rounded-xl max-w-4xl w-full max-h-[90vh] overflow-auto"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="p-6 border-b border-gray-200 dark:border-gray-800 flex justify-between items-start">
              <div>
                <h2 className="text-2xl font-bold text-black dark:text-white">{selectedUser.first_name} {selectedUser.last_name}</h2>
                <p className="text-gray-600 dark:text-gray-400">{selectedUser.email}</p>
                <p className="text-sm text-blue-600 dark:text-blue-400 mt-1">
                  Document Type: {selectedUser.id_document_type.replace('_', ' ').toUpperCase()}
                </p>
              </div>
              <button
                onClick={closeModal}
                className="text-2xl text-gray-500 hover:text-gray-700 dark:text-gray-400 dark:hover:text-gray-200"
              >
                ✕
              </button>
            </div>

            <div className="p-6 bg-gray-50 dark:bg-gray-950">
              <img
                src={selectedImage}
                alt="ID Document Full Size"
                className="w-full h-auto rounded-lg"
              />
            </div>

            <div className="p-6 border-t border-gray-200 dark:border-gray-800 flex gap-4">
              <button
                onClick={() => handleApprove(selectedUser.id)}
                className="flex-1 px-6 py-3 bg-green-500 text-white rounded-lg font-medium hover:bg-green-600 transition-colors flex items-center justify-center gap-2"
              >
                <CheckCircle size={20} />
                Approve ID
              </button>
              <button
                onClick={() => handleReject(selectedUser.id)}
                className="flex-1 px-6 py-3 bg-red-500 text-white rounded-lg font-medium hover:bg-red-600 transition-colors flex items-center justify-center gap-2"
              >
                <XCircle size={20} />
                Reject ID
              </button>
            </div>
          </div>
        </div>
      )}

      {/* Reject Modal */}
      {showRejectModal && (
        <div 
          className="fixed inset-0 flex items-center justify-center z-50" 
          style={{ backgroundColor: 'rgba(0, 0, 0, 0.5)' }}
          onClick={() => {
            setShowRejectModal(false);
            setRejectReason('');
            setRejectUserId(null);
          }}
        >
          <div 
            className="bg-white dark:bg-gray-900 border border-gray-300 dark:border-gray-600 rounded-xl p-6 max-w-md w-full mx-4 shadow-2xl" 
            onClick={(e) => e.stopPropagation()}
          >
            <div className="flex items-center gap-3 mb-4">
              <div className="p-2 bg-red-100 dark:bg-red-900 rounded-full">
                <XCircle size={24} className="text-red-600 dark:text-red-400" />
              </div>
              <h3 className="text-xl font-bold text-black dark:text-white">Reject ID Verification</h3>
            </div>
            <p className="text-gray-700 dark:text-gray-200 mb-4">
              Please provide a reason for rejecting this ID verification:
            </p>
            <textarea
              value={rejectReason}
              onChange={(e) => setRejectReason(e.target.value)}
              placeholder="e.g., Document is blurry, expired, or doesn't match user information"
              className="w-full px-4 py-3 border border-gray-300 dark:border-gray-600 rounded-lg bg-white dark:bg-gray-800 text-black dark:text-white placeholder-gray-400 dark:placeholder-gray-500 focus:outline-none focus:ring-2 focus:ring-red-500 mb-4"
              rows={4}
            />
            <div className="flex gap-3">
              <button
                onClick={(e) => {
                  e.stopPropagation();
                  setShowRejectModal(false);
                  setRejectReason('');
                  setRejectUserId(null);
                }}
                className="flex-1 px-4 py-2 border border-gray-300 dark:border-gray-600 text-black dark:text-white rounded-lg font-medium hover:bg-gray-50 dark:hover:bg-gray-800 transition-colors"
              >
                Cancel
              </button>
              <button
                onClick={(e) => {
                  e.stopPropagation();
                  confirmReject();
                }}
                disabled={!rejectReason.trim()}
                className="flex-1 px-4 py-2 bg-red-500 text-white rounded-lg font-medium hover:bg-red-600 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
              >
                Reject
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
