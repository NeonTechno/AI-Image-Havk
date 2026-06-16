import { useState, useCallback } from 'react';
import { Button } from '@/components/ui/button';
import { UploadZone } from '@/components/upload-zone';
import { ProcessingSpinner } from '@/components/processing-spinner';
import { ResultsTable } from '@/components/results-table';
import { ExportButtons } from '@/components/export-buttons';

export default function Dashboard() {
  const [imageUrl, setImageUrl] = useState<string | null>(null);
  const [isProcessing, setIsProcessing] = useState(false);
  const [results, setResults] = useState<any[] | null>(null);
  const [error, setError] = useState<string | null>(null);

  const handleUpload = async (file: File) => {
    setError(null);
    setImageUrl(URL.createObjectURL(file));
    setIsProcessing(true);
    try {
      // In a real app, we would send the file to the backend and get results
      // For now, we simulate with a delay and mock data
      await new Promise(resolve => setTimeout(resolve, 2000));

      // Mock results - in reality, this comes from the API
      const mockResults = [
        {
          id: 1,
          barcode: "8901234567890",
          category_type: "Beverages",
          segment_type: "Soft Drink",
          manufacturer: "Coca-Cola Industries",
          brand: "Coca-Cola",
          product_name: "Coca-Cola Original Taste",
          weight_unit: "500 ml",
          packaging_type: "Bottle",
          country_of_origin: "India",
          promotional_message: "Taste the Feeling",
          confidence_scores: {
            barcode_confidence: 98,
            category_confidence: 95,
            segment_confidence: 90,
            manufacturer_confidence: 88,
            brand_confidence: 99,
            product_name_confidence: 96,
            weight_confidence: 93,
            packaging_confidence: 90,
            country_confidence: 85,
            promo_confidence: 80
          }
        }
      ];

      setResults(mockResults);
    } catch (err) {
      setError('Failed to process image. Please try again.');
      console.error(err);
    } finally {
      setIsProcessing(false);
    }
  };

  const handleExport = async (format: 'csv' | 'excel') => {
    // In a real app, we would call the backend export endpoints
    alert(`Exporting to ${format.toUpperCase()}...`);
    // Simulate export
    setTimeout(() => {
      alert(`Exported to ${format.toUpperCase()} successfully!`);
    }, 1000);
  };

  return (
    <div className="min-h-screen bg-gray-50 py-12">
      <div className="mx-auto max-w-4xl px-6">
        <header className="mb-8 text-center">
          <h1 className="text-3xl font-bold text-gray-900">
            Image to IMDB Converter
          </h1>
          <p className="mt-2 text-gray-600">
            Upload a product image to extract Item Master Database attributes
          </p>
        </header>

        {error && (
          <div className="mb-6 p-4 bg-red-50 border border-red-200 rounded-lg text-red-600">
            {error}
          </div>
        )}

        <main className="space-y-8">
          {!isProcessing && !results ? (
            <>
              <UploadZone onUpload={handleUpload} />
              {imageUrl && (
                <div className="mt-6">
                  <h2 className="text-lg font-semibold text-gray-900 mb-2">Preview</h2>
                  <img src={imageUrl} alt="Uploaded" className="max-w-xs rounded-lg border border-gray-200" />
                </div>
              )}
            </>
          ) : null}

          {isProcessing && (
            <ProcessingSpinner message="Analyzing image with AI..." />
          )}

          {results && results.length > 0 && (
            <>
              <ResultsTable results={results} />
              <ExportButtons onExport={handleExport} />
            </>
          )}

          {!isProcessing && !results && !imageUrl && (
            <p className="text-center text-gray-500">
              No image uploaded yet. Drag and drop an image above or click to select.
            </p>
          )}
        </main>
      </div>
    </div>
  );
}