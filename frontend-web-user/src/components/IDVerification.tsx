import { useState, useEffect } from 'react';
import { api } from '../services/api';
import { useTheme } from '../contexts/ThemeContext';
import { Moon, Sun, CreditCard, Clock, CheckCircle, XCircle, Upload, AlertCircle } from 'lucide-react';

interface IDVerificationProps {
  onBack?: () => void;
}

export function IDVerification({ onBack }: IDVerificationProps) {
  const [idType, setIdType] = useState('passport');
  const [file, setFile] = useState<File | null>(null);
  const [status, setStatus] = useState<any>(null);
  const [uploading, setUploading] = useState(false);
  const [loading, setLoading] = useState(true);
  const [preview, setPreview] = useState<string | null>(null);
  const [notification, setNotification] = useState<{ message: string; type: 'success' | 'error' } | null>(null);
  const [isUploadMode, setIsUploadMode] = useState(false);
  const { theme, toggleTheme } = useTheme();

  useEffect(() => {
    // Only load status on mount if not in upload mode
    if (!isUploadMode) {
      loadStatus();
    }

    // Poll for updates every 5 seconds
    const interval = setInterval(() => {
      // Only poll if not in upload mode
      if (!isUploadMode) {
        loadStatus();
      }
    }, 5000);

    return () => clearInterval(interval);
  }, [isUploadMode]);

  const loadStatus = async () => {
    // Don't load status if in upload mode
    if (isUploadMode) return;

    try {
      const data = await api.getVerificationStatus();
      setStatus(data);
    } catch (err) {
      console.error('Failed to load verification status:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const selectedFile = e.target.files?.[0] || null;
    setFile(selectedFile);

    if (selectedFile) {
      const reader = new FileReader();
      reader.onload = (e) => {
        setPreview(e.target?.result as string);
      };
      reader.readAsDataURL(selectedFile);
    } else {
      setPreview(null);
    }
  };

  const handleUpload = async () => {
    if (!file) return;

    setUploading(true);
    const formData = new FormData();
    formData.append('id_document', file);
    formData.append('id_type', idType);

    try {
      await api.uploadID(formData);
      setNotification({ message: 'ID uploaded successfully! Awaiting admin review.', type: 'success' });
      setTimeout(() => setNotification(null), 5000);
      setIsUploadMode(false); // Exit upload mode, resume polling
      await loadStatus();
      setFile(null);
      setPreview(null);
    } catch (err) {
      setNotification({ message: 'Upload failed: ' + (err instanceof Error ? err.message : 'Unknown error'), type: 'error' });
      setTimeout(() => setNotification(null), 5000);
    } finally {
      setUploading(false);
    }
  };

  const handleResubmit = () => {
    // Set status to not_submitted to show upload form
    setStatus({ ...status, status: 'not_submitted' });
    // Clear any selected file
    setFile(null);
    setPreview(null);
    // Enable upload mode to pause polling
    setIsUploadMode(true);
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-white dark:bg-black flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-black dark:border-white mx-auto mb-4"></div>
          <p className="text-gray-600 dark:text-gray-400">Loading verification status...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-white dark:bg-black fixed inset-0 overflow-auto">
      {/* Notification Toast */}
      {notification && (
        <div className="fixed top-4 right-4 z-50 animate-fade-in">
          <div className={`px-6 py-4 rounded-lg shadow-lg border ${notification.type === 'success'
            ? 'bg-green-50 dark:bg-green-900 border-green-200 dark:border-green-700 text-green-800 dark:text-green-200'
            : 'bg-red-50 dark:bg-red-900 border-red-200 dark:border-red-700 text-red-800 dark:text-red-200'
            }`}>
            {notification.message}
          </div>
        </div>
      )}

      {/* Header */}
      <header className="border-b border-gray-200 dark:border-gray-800 bg-white dark:bg-black sticky top-0 z-10">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            {onBack && (
              <button
                onClick={onBack}
                className="text-black dark:text-white hover:text-gray-600 dark:hover:text-gray-400 font-medium"
              >
                ← Back to Dashboard
              </button>
            )}
            <div className="ml-auto">
              <button
                onClick={toggleTheme}
                className="p-2 rounded-lg hover:bg-gray-100 dark:hover:bg-gray-900 transition-colors"
                aria-label="Toggle theme"
              >
                {theme === 'light' ? <Moon size={20} /> : <Sun size={20} />}
              </button>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="text-center mb-8">
          <div className="flex justify-center mb-4">
            <CreditCard size={48} className="text-blue-600 dark:text-blue-400" />
          </div>
          <h1 className="text-3xl font-bold text-black dark:text-white mb-2">
            ID Verification
          </h1>
          <p className="text-gray-600 dark:text-gray-400">
            Verify your identity to access all features
          </p>
        </div>

        <div className="bg-white dark:bg-black border border-gray-200 dark:border-gray-800 rounded-xl p-8">
          {/* Reset Banner */}
          {status?.rejection_reason && status.status === 'not_submitted' && (
            <div className="bg-yellow-50 dark:bg-yellow-900 border border-yellow-200 dark:border-yellow-700 rounded-xl p-6 mb-6">
              <div className="flex items-start gap-3">
                <AlertCircle size={24} className="text-yellow-600 dark:text-yellow-400 flex-shrink-0 mt-1" />
                <div>
                  <h3 className="font-semibold text-yellow-900 dark:text-yellow-100 mb-2">
                    Verification Reset by Administrator
                  </h3>
                  <p className="text-yellow-800 dark:text-yellow-200 text-sm mb-2">
                    {status.rejection_reason}
                  </p>
                  <p className="text-yellow-700 dark:text-yellow-300 text-sm">
                    Please upload a new ID document to verify your account.
                  </p>
                </div>
              </div>
            </div>
          )}

          {status?.status === 'not_submitted' && (
            <div className="space-y-6">
              {/* Document Type */}
              <div>
                <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                  Document Type
                </label>
                <select
                  value={idType}
                  onChange={(e) => setIdType(e.target.value)}
                  className="w-full px-4 py-2 bg-white dark:bg-black border border-gray-300 dark:border-gray-700 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 text-black dark:text-white"
                >
                  <option value="passport">Passport</option>
                  <option value="drivers_license">Driver's License</option>
                  <option value="national_id">National ID</option>
                  <option value="other">Other Government ID</option>
                </select>
              </div>

              {/* File Upload */}
              <div>
                <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                  Upload ID Document
                </label>
                <input
                  type="file"
                  accept="image/*"
                  onChange={handleFileChange}
                  className="w-full px-4 py-2 bg-white dark:bg-black border-2 border-dashed border-gray-300 dark:border-gray-700 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 text-black dark:text-white file:mr-4 file:py-2 file:px-4 file:rounded-lg file:border-0 file:text-sm file:font-semibold file:bg-gray-100 dark:file:bg-gray-900 file:text-black dark:file:text-white hover:file:bg-gray-200 dark:hover:file:bg-gray-800"
                />
                <p className="mt-2 text-xs text-gray-500 dark:text-gray-400">
                  📸 Accepted formats: JPG, PNG, GIF. Max size: 10MB
                </p>
              </div>

              {/* Preview */}
              {preview && (
                <div>
                  <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                    Preview
                  </label>
                  <img
                    src={preview}
                    alt="ID Preview"
                    className="w-full max-h-96 object-contain border border-gray-200 dark:border-gray-800 rounded-lg"
                  />
                </div>
              )}

              {/* Upload Button */}
              <button
                onClick={handleUpload}
                disabled={!file || uploading}
                className="w-full px-4 py-3 bg-black dark:bg-white text-white dark:text-black rounded-lg font-medium hover:opacity-80 transition-opacity disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center gap-2"
              >
                <Upload size={20} />
                {uploading ? 'Uploading...' : 'Upload ID Document'}
              </button>
            </div>
          )}

          {status?.status === 'pending' && (
            <div className="text-center py-8">
              <div className="flex justify-center mb-4">
                <Clock size={64} className="text-blue-600 dark:text-blue-400" />
              </div>
              <h2 className="text-2xl font-bold text-black dark:text-white mb-2">
                Under Review
              </h2>
              <p className="text-gray-600 dark:text-gray-400 mb-6">
                Your ID document is being reviewed by our admin team.
                This usually takes 1-2 business days.
              </p>
              <div className="bg-gray-50 dark:bg-gray-950 border border-gray-200 dark:border-gray-800 rounded-lg p-4 inline-block">
                <p className="text-sm text-gray-700 dark:text-gray-300">
                  <strong>Document Type:</strong> {status.document_type}
                </p>
                <p className="text-sm text-gray-700 dark:text-gray-300">
                  <strong>Submitted:</strong> {new Date(status.submitted_at).toLocaleDateString()}
                </p>
              </div>
            </div>
          )}

          {status?.status === 'approved' && (
            <div className="text-center py-8">
              <div className="flex justify-center mb-4">
                <CheckCircle size={64} className="text-green-600 dark:text-green-400" />
              </div>
              <h2 className="text-2xl font-bold text-black dark:text-white mb-2">
                Verified!
              </h2>
              <p className="text-gray-600 dark:text-gray-400 mb-6">
                Your identity has been successfully verified.
                You now have access to all platform features.
              </p>
              <div className="bg-green-50 dark:bg-green-950 border border-green-200 dark:border-green-800 rounded-lg p-4 inline-block">
                <p className="text-sm text-green-700 dark:text-green-300">
                  <strong>Verified:</strong> {new Date(status.reviewed_at).toLocaleDateString()}
                </p>
              </div>
            </div>
          )}

          {status?.status === 'rejected' && (
            <div className="text-center py-8">
              <div className="flex justify-center mb-4">
                <XCircle size={64} className="text-red-600 dark:text-red-400" />
              </div>
              <h2 className="text-2xl font-bold text-black dark:text-white mb-2">
                Verification Failed
              </h2>
              <p className="text-gray-600 dark:text-gray-400 mb-6">
                Unfortunately, your ID document could not be verified.
              </p>
              <div className="bg-red-50 dark:bg-red-950 border border-red-200 dark:border-red-800 rounded-lg p-4 mb-6">
                <p className="text-sm text-red-700 dark:text-red-300">
                  <strong>Reason:</strong> {status.rejection_reason}
                </p>
              </div>
              <button
                onClick={handleResubmit}
                className="px-6 py-3 bg-black dark:bg-white text-white dark:text-black rounded-lg font-medium hover:opacity-80 transition-opacity flex items-center justify-center gap-2"
              >
                <Upload size={20} />
                Upload New Document
              </button>
            </div>
          )}
        </div>

        {/* Help Section */}
        <div className="mt-8 bg-blue-50 dark:bg-blue-950 border border-blue-200 dark:border-blue-800 rounded-xl p-6">
          <h3 className="text-lg font-semibold text-blue-900 dark:text-blue-100 mb-3">
            💡 Tips for successful verification:
          </h3>
          <ul className="space-y-2 text-sm text-blue-700 dark:text-blue-300">
            <li>• Ensure the document is clearly visible and not blurry</li>
            <li>• All text should be readable</li>
            <li>• Document should be valid and not expired</li>
            <li>• Photo should show the full document</li>
          </ul>
        </div>
      </main>
    </div>
  );
}
