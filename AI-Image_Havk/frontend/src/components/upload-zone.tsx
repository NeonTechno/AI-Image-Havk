import { DragDrop } from '@/components/ui/drag-drop';
import { Button } from '@/components/ui/button';
import { useState } from 'react';

export function UploadZone({ onUpload }: { onUpload: (file: File) => Promise<void> }) {
  const [isDragActive, setIsDragActive] = useState(false);

  const handleDragEnter = (e: React.DragEvent) => {
    e.preventDefault();
    setIsDragActive(true);
  };

  const handleDragLeave = (e: React.DragEvent) => {
    e.preventDefault();
    setIsDragActive(false);
  };

  const handleDrop = (e: React.DragEvent) => {
    e.preventDefault();
    setIsDragActive(false);
    const file = e.dataTransfer.files[0];
    if (file) {
      onUpload(file);
    }
  };

  const handleFileSelect = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files[0];
    if (file) {
      await onUpload(file);
      e.target.value = ''; // Reset input
    }
  };

  return (
    <div
      onDragEnter={handleDragEnter}
      onDragLeave={handleDragLeave}
      onDrop={handleDrop}
      className={`relative flex h-[200px] w-full flex-col items-center justify-center rounded-lg border-2 border-dashed p-6 pointer-events ${isDragActive ? 'border-primary-500 bg-primary-50' : 'border-gray-300 bg-gray-50'} hover:border-primary-400`}
    >
      <input type="file" accept="image/*" className="hidden" onChange={handleFileSelect} />
      <DragDrop className="mb-4 h-8 w-8 text-primary-400" />
      <h3 className="mb-2 text-lg font-semibold text-gray-900">
        Drag & drop an image here, or click to select
      </h3>
      <p className="mb-4 text-sm text-gray-600">
        Supported formats: JPG, PNG, BMP, TIFF
      </p>
      <Button
        onClick={() => document.querySelector('input[type="file"]')?.click()}
        className="mt-4"
      >
        Browse Files
      </Button>
    </div>
  );
}