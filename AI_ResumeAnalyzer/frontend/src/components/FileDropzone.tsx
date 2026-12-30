import React, { useState } from 'react';
import { UploadCloud } from 'lucide-react';

interface FileDropzoneProps {
  onFileSelect: (file: File) => void;
  acceptedExtensions?: string[];
}

export const FileDropzone: React.FC<FileDropzoneProps> = ({
  onFileSelect,
  acceptedExtensions = ['.pdf', '.docx'],
}) => {
  const [dragging, setDragging] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const validateAndEmit = (file: File) => {
    const lower = file.name.toLowerCase();
    const ok = acceptedExtensions.some((ext) => lower.endsWith(ext));
    if (!ok) {
      setError(`Unsupported file. Accepted: ${acceptedExtensions.join(', ')}`);
      return;
    }
    setError(null);
    onFileSelect(file);
  };

  return (
    <div className="space-y-2">
      <label
        onDragOver={(e) => {
          e.preventDefault();
          setDragging(true);
        }}
        onDragLeave={() => setDragging(false)}
        onDrop={(e) => {
          e.preventDefault();
          setDragging(false);
          if (e.dataTransfer.files[0]) validateAndEmit(e.dataTransfer.files[0]);
        }}
        className={`flex flex-col items-center justify-center p-8 border-2 border-dashed rounded-xl cursor-pointer transition-colors ${
          dragging ? 'border-indigo-500 bg-indigo-50' : 'border-slate-300 hover:border-indigo-400'
        }`}
      >
        <UploadCloud className="w-8 h-8 text-indigo-500 mb-2" />
        <span className="text-sm font-medium text-slate-700">
          Drop your resume here or click to browse
        </span>
        <span className="text-xs text-slate-500 mt-1">{acceptedExtensions.join(' / ')}</span>
        <input
          type="file"
          accept={acceptedExtensions.join(',')}
          className="hidden"
          onChange={(e) => {
            if (e.target.files?.[0]) validateAndEmit(e.target.files[0]);
          }}
        />
      </label>
      {error && (
        <p role="alert" className="text-xs text-rose-600">
          {error}
        </p>
      )}
    </div>
  );
};
