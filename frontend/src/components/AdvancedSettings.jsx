import React, { useState } from 'react';
import { Settings, Info } from 'lucide-react';

const AdvancedSettings = ({ settings, onChange }) => {
  const [isExpanded, setIsExpanded] = useState(false);

  return (
    <div className="card">
      <button
        onClick={() => setIsExpanded(!isExpanded)}
        className="w-full flex items-center justify-between text-left"
      >
        <div className="flex items-center space-x-3">
          <Settings className="h-5 w-5 text-gray-600" />
          <h3 className="text-lg font-bold text-gray-800">Advanced Settings</h3>
        </div>
        <span className="text-2xl text-gray-400">
          {isExpanded ? '−' : '+'}
        </span>
      </button>

      {isExpanded && (
        <div className="mt-6 space-y-6 slide-in">
          {/* Language Selection */}
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Language Code (Optional)
              <span className="ml-2 text-gray-500 text-xs">Auto-detect if not specified</span>
            </label>
            <input
              type="text"
              value={settings.language}
              onChange={(e) => onChange({ ...settings, language: e.target.value })}
              placeholder="e.g., en, es, fr"
              className="input-field"
              maxLength="5"
            />
            <p className="mt-1 text-xs text-gray-500">
              Common codes: en (English), es (Spanish), fr (French), de (German), zh (Chinese)
            </p>
          </div>

          {/* Context Prompt */}
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Context Prompt (Optional)
              <span className="ml-2 text-gray-500 text-xs">Helps improve accuracy</span>
            </label>
            <textarea
              value={settings.prompt}
              onChange={(e) => onChange({ ...settings, prompt: e.target.value })}
              placeholder="e.g., Medical consultation, Technical interview, Business meeting..."
              className="input-field min-h-[80px]"
              maxLength="500"
            />
            <p className="mt-1 text-xs text-gray-500">
              Provide context about the audio content for better transcription accuracy
            </p>
          </div>

          {/* Response Format */}
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Output Format
            </label>
            <select
              value={settings.format}
              onChange={(e) => onChange({ ...settings, format: e.target.value })}
              className="input-field"
            >
              <option value="verbose_json">Detailed (with segments & confidence)</option>
              <option value="json">Standard JSON</option>
              <option value="text">Plain Text</option>
              <option value="srt">SRT Subtitles</option>
              <option value="vtt">VTT Subtitles</option>
            </select>
          </div>

          {/* Confidence Threshold */}
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Confidence Threshold
              <span className="ml-2 text-gray-500 text-xs">Minimum quality score</span>
            </label>
            <div className="flex items-center space-x-4">
              <input
                type="range"
                min="0"
                max="1"
                step="0.05"
                value={settings.confidenceThreshold}
                onChange={(e) => onChange({ ...settings, confidenceThreshold: parseFloat(e.target.value) })}
                className="flex-1"
              />
              <span className="font-semibold text-gray-800 min-w-[60px]">
                {(settings.confidenceThreshold * 100).toFixed(0)}%
              </span>
            </div>
            <div className="mt-2 flex justify-between text-xs text-gray-500">
              <span>Low (50%)</span>
              <span>Medium (70%)</span>
              <span>High (90%)</span>
            </div>
          </div>

          {/* Info Box */}
          <div className="bg-blue-50 border border-blue-200 rounded-lg p-4">
            <div className="flex items-start space-x-3">
              <Info className="h-5 w-5 text-blue-600 flex-shrink-0 mt-0.5" />
              <div className="text-sm text-blue-800">
                <p className="font-semibold mb-1">Tips for better results:</p>
                <ul className="list-disc list-inside space-y-1 text-blue-700">
                  <li>Specify language when known for faster processing</li>
                  <li>Add context prompt for technical or specialized content</li>
                  <li>Use higher confidence threshold for critical transcriptions</li>
                  <li>Clear audio with minimal background noise works best</li>
                </ul>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default AdvancedSettings;
