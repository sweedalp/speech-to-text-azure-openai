import React, { useState } from 'react';
import { AlertTriangle, CheckCircle, XCircle, Info } from 'lucide-react';

const TranscriptResult = ({ result, onCorrect }) => {
  const [isEditing, setIsEditing] = useState(false);
  const [editedText, setEditedText] = useState(result.text || '');

  const { validation, file_info, language, duration, avg_confidence, segments } = result;

  const getConfidenceBadge = () => {
    if (!validation || !validation.confidence_level) return null;

    const level = validation.confidence_level;
    const score = validation.confidence;

    const badges = {
      High: { color: 'badge-success', icon: CheckCircle },
      Medium: { color: 'badge-warning', icon: AlertTriangle },
      Low: { color: 'badge-error', icon: XCircle },
      Unknown: { color: 'badge-info', icon: Info },
    };

    const badge = badges[level] || badges.Unknown;
    const Icon = badge.icon;

    return (
      <span className={`badge ${badge.color} flex items-center space-x-1`}>
        <Icon className="h-4 w-4" />
        <span>{level} {score !== null && `(${(score * 100).toFixed(1)}%)`}</span>
      </span>
    );
  };

  const handleSaveEdit = () => {
    onCorrect(editedText);
    setIsEditing(false);
  };

  return (
    <div className="space-y-6 slide-in">
      {/* File Information */}
      {file_info && (
        <div className="card">
          <h3 className="text-lg font-bold text-gray-800 mb-4">File Information</h3>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
            <div>
              <p className="text-sm text-gray-500">File Name</p>
              <p className="font-semibold text-gray-800">{file_info.name}</p>
            </div>
            <div>
              <p className="text-sm text-gray-500">Size</p>
              <p className="font-semibold text-gray-800">{file_info.size_mb.toFixed(2)} MB</p>
            </div>
            <div>
              <p className="text-sm text-gray-500">Format</p>
              <p className="font-semibold text-gray-800">{file_info.extension}</p>
            </div>
            {duration && (
              <div>
                <p className="text-sm text-gray-500">Duration</p>
                <p className="font-semibold text-gray-800">{duration.toFixed(1)}s</p>
              </div>
            )}
          </div>
        </div>
      )}

      {/* Validation Status */}
      {validation && (
        <div className="card">
          <div className="flex items-center justify-between mb-4">
            <h3 className="text-lg font-bold text-gray-800">Validation Status</h3>
            {getConfidenceBadge()}
          </div>
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-4">
            <div>
              <p className="text-sm text-gray-500">Word Count</p>
              <p className="font-semibold text-gray-800">{validation.word_count}</p>
            </div>
            <div>
              <p className="text-sm text-gray-500">Character Count</p>
              <p className="font-semibold text-gray-800">{validation.char_count}</p>
            </div>
            {language && (
              <div>
                <p className="text-sm text-gray-500">Language</p>
                <p className="font-semibold text-gray-800 uppercase">{language}</p>
              </div>
            )}
          </div>

          {validation.issues && validation.issues.length > 0 && (
            <div className="bg-yellow-50 border border-yellow-200 rounded-lg p-4">
              <div className="flex items-start space-x-3">
                <AlertTriangle className="h-5 w-5 text-yellow-600 flex-shrink-0 mt-0.5" />
                <div>
                  <p className="font-semibold text-yellow-800 mb-2">Validation Issues:</p>
                  <ul className="list-disc list-inside space-y-1">
                    {validation.issues.map((issue, idx) => (
                      <li key={idx} className="text-sm text-yellow-700">{issue}</li>
                    ))}
                  </ul>
                </div>
              </div>
            </div>
          )}
        </div>
      )}

      {/* Transcript */}
      <div className="card">
        <div className="flex items-center justify-between mb-4">
          <h3 className="text-lg font-bold text-gray-800">Transcript</h3>
          <button
            onClick={() => setIsEditing(!isEditing)}
            className="text-sm text-blue-600 hover:text-blue-700 font-medium"
          >
            {isEditing ? 'Cancel' : 'Edit'}
          </button>
        </div>

        {isEditing ? (
          <div>
            <textarea
              value={editedText}
              onChange={(e) => setEditedText(e.target.value)}
              className="input-field min-h-[200px] font-mono text-sm"
              placeholder="Edit transcript..."
            />
            <div className="mt-4 flex space-x-3">
              <button onClick={handleSaveEdit} className="btn-primary">
                Save Changes
              </button>
              <button onClick={() => setIsEditing(false)} className="btn-secondary">
                Cancel
              </button>
            </div>
          </div>
        ) : (
          <div className="bg-gray-50 rounded-lg p-6">
            <p className="text-gray-800 leading-relaxed whitespace-pre-wrap">
              {editedText || 'No transcript available'}
            </p>
          </div>
        )}

        <div className="mt-4 flex space-x-3">
          <button
            onClick={() => navigator.clipboard.writeText(editedText)}
            className="btn-secondary text-sm"
          >
            📋 Copy to Clipboard
          </button>
          <button
            onClick={() => {
              const blob = new Blob([editedText], { type: 'text/plain' });
              const url = URL.createObjectURL(blob);
              const a = document.createElement('a');
              a.href = url;
              a.download = `transcript_${Date.now()}.txt`;
              a.click();
            }}
            className="btn-secondary text-sm"
          >
            💾 Download
          </button>
        </div>
      </div>

      {/* Segments (if available) */}
      {segments && segments.length > 0 && (
        <div className="card">
          <h3 className="text-lg font-bold text-gray-800 mb-4">Transcript Segments</h3>
          <div className="space-y-3 max-h-96 overflow-y-auto">
            {segments.map((segment, idx) => (
              <div key={idx} className="bg-gray-50 rounded-lg p-4 hover:bg-gray-100 transition-colors">
                <div className="flex items-start justify-between mb-2">
                  <span className="text-xs font-mono text-gray-500">
                    {segment.start.toFixed(2)}s - {segment.end.toFixed(2)}s
                  </span>
                  {segment.confidence !== null && (
                    <span className="text-xs badge badge-info">
                      {(segment.confidence * 100).toFixed(1)}%
                    </span>
                  )}
                </div>
                <p className="text-sm text-gray-800">{segment.text}</p>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};

export default TranscriptResult;
