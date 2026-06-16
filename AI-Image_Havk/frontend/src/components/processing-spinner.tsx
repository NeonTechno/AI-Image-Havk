import { Loader2 } from 'lucide-react';

export function ProcessingSpinner({ message }: { message: string }) {
  return (
    <div className="flex flex-col items-center justify-center py-12">
      <Loader2 className="h-12 w-12 animate-spin text-primary-500 mb-4" />
      <p className="text-lg text-gray-600">{message}</p>
    </div>
  );
}