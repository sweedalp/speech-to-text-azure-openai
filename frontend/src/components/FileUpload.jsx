import React, { useState, useCallback } from 'react';
import { useDropzone } from 'react-dropzone';
import { Upload, FileAudio, X, AlertCircle } from 'lucide-react';

const FileUpload = ({ onFileSelect, supportedFormats, maxSizeMB }) => {
  const [selectedFile, setSelectedFile] = useState(null);
  const [error, setError] = useState(null);

  const onDrop = useCallback((acceptedFiles, rejectedFiles) => {
    setError(null);

    if (rejectedFiles.length > 0) {
      const rejection = rejectedFiles[0];
      if (rejection.errors[0]?.code === 'file-too-large') {
        setError(`File is too large. Maximum size is ${maxSizeMB} MB`);
      } else if (rejection.errors[0]?.code === 'file-invalid-type') {
        setError(`Invalid file type. Supported formats: ${supportedFormats.join(', ')}`);
      } else {
        setError('File rejected. Please try another file.');
      }
      return;
    }

    if (acceptedFiles.length > 0) {
      const file = acceptedFiles[0];
      setSelectedFile(file);
      onFileSelect(file);
    }
  }, [onFileSelect, supportedFormats, maxSizeMB]);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'audio/*': supportedFormats,
    },
    maxSize: maxSizeMB * 1024 * 1024,
    multiple: false,
  });

  const removeFile = () => {
    setSelectedFile(null);
    setError(null);
    onFileSelect(null);
  };

  return (
    <div className="w-full">
      {!selectedFile ? (
        <div
          {...getRootProps()}
          className={`
            border-3 border-dashed rounded-2xl p-12 text-center cursor-pointer
            transition-all duration-300 hover:border-blue-500 hover:bg-blue-50/50
            ${isDragActive ? 'dropzone-active' : 'border-gray-300 bg-gray-50/50'}
          `}
        >
          <input {...getInputProps()} />
          <Upload className={`mx-auto h-16 w-16 mb-4 ${isDragActive ? 'text-blue-600' : 'text-gray-400'}`} />
          
          {isDragActive ? (
            <p className="text-lg font-semibold text-blue-600">Drop the audio file here...</p>
          ) : (
            <>
              <p className="text-lg font-semibold text-gray-700 mb-2">
                Drag & drop an audio file here
              </p>
              <p className="text-sm text-gray-500 mb-4">or click to browse</p>
              <div className="flex flex-wrap justify-center gap-2 mb-4">
                {supportedFormats.map((format) => (
                  <span key={format} className="badge badge-info text-xs">
                    {format}
                  </span>
                ))}
              </div>
              <p className="text-xs text-gray-400">Maximum file size: {maxSizeMB} MB</p>
            </>
          )}
        </div>
      ) : (
        <div className="card slide-in">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-4">
              <div className="bg-blue-100 p-3 rounded-lg">
                <FileAudio className="h-8 w-8 text-blue-600" />
              </div>
              <div>
                <p className="font-semibold text-gray-800">{selectedFile.name}</p>
                <p className="text-sm text-gray-500">
                  {(selectedFile.size / (1024 * 1024)).toFixed(2)} MB
                </p>
              </div>
            </div>
            <button
              onClick={removeFile}
              className="p-2 hover:bg-gray-100 rounded-lg transition-colors"
              title="Remove file"
            >
              <X className="h-5 w-5 text-gray-500" />
            </button>
          </div>
        </div>
      )}

      {error && (
        <div className="mt-4 p-4 bg-red-50 border border-red-200 rounded-lg flex items-start space-x-3 slide-in">
          <AlertCircle className="h-5 w-5 text-red-600 flex-shrink-0 mt-0.5" />
          <p className="text-sm text-red-800">{error}</p>
        </div>
      )}
    </div>
  );
};

export default FileUpload;
