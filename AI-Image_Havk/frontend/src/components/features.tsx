export function Features() {
  return (
    <section className="py-20 bg-white">
      <div className="mx-auto max-w-7xl px-6 lg:px-8">
        <h2 className="mx-auto max-w-2xl text-center pb-10">
          <span className="block text-3xl font-bold tracking-tight text-gray-900 sm:text-4xl">
            Powerful Features
          </span>
        </h2>
        <div className="grid gap-8 sm:grid-cols-2 lg:grid-cols-3">
          {/* Feature 1: Barcode Detection */}
          <div className="flex flex-col items-center text-center p-6 border rounded-lg">
            <div className="flex h-12 w-12 items-center justify-center rounded-lg bg-primary-500/10 mb-4">
              <svg className="h-6 w-6 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M4 6h16M4 10h16M4 14h16M4 18h16" />
              </svg>
            </div>
            <h3 className="mb-3 text-lg font-semibold text-gray-900">Barcode Detection</h3>
            <p className="text-sm text-gray-600">
              Automatically detect and validate barcodes (EAN-13, UPC, EAN-8) from product images.
            </p>
          </div>
          {/* Feature 2: Multi-Stage OCR */}
          <div className="flex flex-col items-center text-center p-6 border rounded-lg">
            <div className="flex h-12 w-12 items-center justify-center rounded-lg bg-primary-500/10 mb-4">
              <svg className="h-6 w-6 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 12h6m2 0a2 2 0 110-4 2 2 0 010 4zm-8 6a2 2 0 110-4 2 2 0 010 4zm0 0v3m0-3h.01M15 12a3 3 0 110-6 3 3 0 010 6zm3 2h-3.586a1 1 0 00-.707.293l-1.414 1.414a1 1 0 001.415 1.415H18a1 1 0 001-1v-2Z"/>
              </svg>
            </div>
            <h3 className="mb-3 text-lg font-semibold text-gray-900">Multi-Stage OCR</h3>
            <p className="text-sm text-gray-600">
              Combines EasyOCR and PaddleOCR for accurate text extraction from product labels.
            </p>
          </div>
          {/* Feature 3: AI Vision Analysis */}
          <div className="flex flex-col items-center text-center p-6 border rounded-lg">
            <div className="flex h-12 w-12 items-center justify-center rounded-lg bg-primary-500/10 mb-4">
              <svg className="h-6 w-6 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M13 10V3L4 14h7v7l9-11h-7z"/>
              </svg>
            </div>
            <h3 className="mb-3 text-lg font-semibold text-gray-900">AI Vision Analysis</h3>
            <p className="text-sm text-gray-600">
              Leverages Google Gemini 2.5 Pro Vision to extract structured product information.
            </p>
          </div>
          {/* Feature 4: Validation & Confidence */}
          <div className="flex flex-col items-center text-center p-6 border rounded-lg">
            <div className="flex h-12 w-12 items-center justify-center rounded-lg bg-primary-500/10 mb-4">
              <svg className="h-6 w-6 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/>
              </svg>
            </div>
            <h3 className="mb-3 text-lg font-semibold text-gray-900">Validation & Confidence</h3>
            <p className="text-sm text-gray-600">
              Intelligent validation with confidence scores for each extracted field.
            </p>
          </div>
          {/* Feature 5: Duplicate Detection */}
          <div className="flex flex-col items-center text-center p-6 border rounded-lg">
            <div className="flex h-12 w-12 items-center justify-center rounded-lg bg-primary-500/10 mb-4">
              <svg className="h-6 w-6 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V9a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"/>
              </svg>
            </div>
            <h3 className="mb-3 text-lg font-semibold text-gray-900">Duplicate Detection</h3>
            <p className="text-sm text-gray-600">
              Identifies potential duplicate products using fuzzy matching algorithms.
            </p>
          </div>
          {/* Feature 6: Export Options */}
          <div className="flex flex-col items-center text-center p-6 border rounded-lg">
            <div className="flex h-12 w-12 items-center justify-center rounded-lg bg-primary-500/10 mb-4">
              <svg className="h-6 w-6 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M8 7H3a2 2 0 00-2 2v2a2 2 0 002 2h3m18 0h-3a2 2 0 01-2-2v-2a2 2 0 012-2h3M3 16h18"/>
              </svg>
            </div>
            <h3 className="mb-3 text-lg font-semibold text-gray-900">Export Options</h3>
            <p className="text-sm text-gray-600">
              Export extracted data as CSV or Excel for easy database import.
            </p>
          </div>
        </div>
      </div>
    </section>
  );
}