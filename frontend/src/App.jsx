import React, { useState, useEffect } from 'react';
import { Mic, Sparkles, Zap, Shield, FileAudio } from 'lucide-react';
import FileUpload from './components/FileUpload';
import LoadingIndicator from './components/LoadingIndicator';
import TranscriptResult from './components/TranscriptResult';
import AdvancedSettings from './components/AdvancedSettings';
import { speechToTextAPI } from './services/api';
import './index.css';

function App() {
  const [file, setFile] = useState(null);
  const [config, setConfig] = useState(null);
  const [settings, setSettings] = useState({
    language: '',
    prompt: '',
    format: 'verbose_json',
    confidenceThreshold: 0.7,
  });
  const [loading, setLoading] = useState(false);
  const [loadingMessage, setLoadingMessage] = useState('');
  const [loadingStatus, setLoadingStatus] = useState('loading');
  const [uploadProgress, setUploadProgress] = useState(0);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  // Load configuration on mount
  useEffect(() => {
    const loadConfig = async () => {
      try {
        const configData = await speechToTextAPI.getConfig();
        setConfig(configData);
        setSettings((prev) => ({
          ...prev,
          confidenceThreshold: configData.confidence_threshold,
        }));
      } catch (err) {
        console.error('Failed to load config:', err);
      }
    };
    loadConfig();
  }, []);

  const handleFileSelect = (selectedFile) => {
    setFile(selectedFile);
    setResult(null);
    setError(null);
  };

  const handleTranscribe = async () => {
    if (!file) return;

    setLoading(true);
    setLoadingStatus('loading');
    setLoadingMessage('Uploading file...');
    setUploadProgress(0);
    setError(null);
    setResult(null);

    try {
      const formData = new FormData();
      formData.append('file', file);
      if (settings.language) formData.append('language', settings.language);
      if (settings.prompt) formData.append('prompt', settings.prompt);
      formData.append('format', settings.format);
      formData.append('confidence_threshold', settings.confidenceThreshold);

      const response = await speechToTextAPI.transcribe(formData, (progressEvent) => {
        const progress = Math.round((progressEvent.loaded * 100) / progressEvent.total);
        setUploadProgress(progress);
        
        if (progress < 100) {
          setLoadingMessage(`Uploading file... ${progress}%`);
        } else {
          setLoadingMessage('Processing transcription...');
        }
      });

      if (response.success) {
        setLoadingStatus('success');
        setLoadingMessage('Transcription completed successfully!');
        setResult(response);
        
        // Clear success message after a moment
        setTimeout(() => {
          setLoading(false);
        }, 1500);
      } else {
        throw new Error(response.error || 'Transcription failed');
      }
    } catch (err) {
      setLoadingStatus('error');
      setLoadingMessage(err.response?.data?.error || err.message || 'An error occurred');
      setError(err.response?.data?.error || err.message || 'An error occurred');
      
      setTimeout(() => {
        setLoading(false);
      }, 3000);
    }
  };

  const handleCorrectTranscript = (correctedText) => {
    setResult((prev) => ({
      ...prev,
      text: correctedText,
    }));
  };

  const handleReset = () => {
    setFile(null);
    setResult(null);
    setError(null);
    setLoading(false);
    setUploadProgress(0);
  };

  return (
    <div className="min-h-screen py-8 px-4 sm:px-6 lg:px-8">
      <div className="max-w-6xl mx-auto">
        {/* Header */}
        <div className="text-center mb-12">
          <div className="flex items-center justify-center mb-4">
            <div className="bg-gradient-to-r from-blue-600 to-indigo-600 p-4 rounded-2xl shadow-lg">
              <Mic className="h-12 w-12 text-white" />
            </div>
          </div>
          <h1 className="text-5xl font-extrabold gradient-text mb-4">
            Speech-to-Text Utility
          </h1>
          <p className="text-xl text-gray-600 max-w-2xl mx-auto">
            Convert your audio files to accurate text transcripts using Azure OpenAI Whisper
          </p>
        </div>

        {/* Features */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4 mb-12">
          <div className="card text-center hover:shadow-2xl transition-shadow">
            <FileAudio className="h-8 w-8 text-blue-600 mx-auto mb-3" />
            <h3 className="font-semibold text-gray-800 mb-1">Multi-Format</h3>
            <p className="text-sm text-gray-600">WAV, MP3, M4A, FLAC & more</p>
          </div>
          <div className="card text-center hover:shadow-2xl transition-shadow">
            <Zap className="h-8 w-8 text-yellow-600 mx-auto mb-3" />
            <h3 className="font-semibold text-gray-800 mb-1">Auto-Retry</h3>
            <p className="text-sm text-gray-600">Reliable API with retry logic</p>
          </div>
          <div className="card text-center hover:shadow-2xl transition-shadow">
            <Sparkles className="h-8 w-8 text-purple-600 mx-auto mb-3" />
            <h3 className="font-semibold text-gray-800 mb-1">Confidence Scores</h3>
            <p className="text-sm text-gray-600">Quality metrics & validation</p>
          </div>
          <div className="card text-center hover:shadow-2xl transition-shadow">
            <Shield className="h-8 w-8 text-green-600 mx-auto mb-3" />
            <h3 className="font-semibold text-gray-800 mb-1">Secure</h3>
            <p className="text-sm text-gray-600">Azure OpenAI powered</p>
          </div>
        </div>

        {/* Main Content */}
        <div className="space-y-8">
          {/* File Upload */}
          {config && (
            <FileUpload
              onFileSelect={handleFileSelect}
              supportedFormats={config.supported_formats}
              maxSizeMB={config.max_file_size_mb}
            />
          )}

          {/* Advanced Settings */}
          {file && !result && (
            <AdvancedSettings settings={settings} onChange={setSettings} />
          )}

          {/* Transcribe Button */}
          {file && !result && (
            <div className="flex justify-center space-x-4">
              <button
                onClick={handleTranscribe}
                disabled={loading}
                className="btn-primary text-lg px-12"
              >
                {loading ? (
                  <span className="flex items-center space-x-2">
                    <div className="loading-spinner h-5 w-5"></div>
                    <span>Processing...</span>
                  </span>
                ) : (
                  <span className="flex items-center space-x-2">
                    <Mic className="h-5 w-5" />
                    <span>Transcribe Audio</span>
                  </span>
                )}
              </button>
              {!loading && (
                <button onClick={handleReset} className="btn-secondary">
                  Clear
                </button>
              )}
            </div>
          )}

          {/* Loading Indicator */}
          {loading && (
            <LoadingIndicator
              status={loadingStatus}
              message={loadingMessage}
              progress={uploadProgress < 100 ? uploadProgress : undefined}
            />
          )}

          {/* Error Display */}
          {error && !loading && (
            <div className="card border-2 border-red-500 bg-red-50">
              <div className="flex items-start space-x-3">
                <div className="bg-red-100 p-2 rounded-lg">
                  <FileAudio className="h-6 w-6 text-red-600" />
                </div>
                <div className="flex-1">
                  <h3 className="font-bold text-red-800 mb-1">Transcription Failed</h3>
                  <p className="text-sm text-red-700">{error}</p>
                  <button
                    onClick={handleReset}
                    className="mt-4 text-sm font-medium text-red-600 hover:text-red-700"
                  >
                    Try Another File →
                  </button>
                </div>
              </div>
            </div>
          )}

          {/* Result Display */}
          {result && !loading && (
            <>
              <TranscriptResult result={result} onCorrect={handleCorrectTranscript} />
              <div className="flex justify-center">
                <button onClick={handleReset} className="btn-primary">
                  Transcribe Another File
                </button>
              </div>
            </>
          )}
        </div>

        {/* Footer */}
        <div className="mt-16 text-center text-sm text-gray-500">
          <p>Powered by Azure OpenAI Whisper API</p>
          <p className="mt-2">
            Built with React, Tailwind CSS, and Flask
          </p>
        </div>
      </div>
    </div>
  );
}

export default App;
