import { Button } from '@/components/ui/button';

export function ExportButtons({ onExport }: { onExport: (format: 'csv' | 'excel') => Promise<void> }) {
  const handleExportCSV = async () => {
    await onExport('csv');
  };

  const handleExportExcel = async () => {
    await onExport('excel');
  };

  return (
    <div className="flex flex-col sm:flex-row sm:space-x-4 mt-6 space-y-4">
      <Button
        onClick={handleExportCSV}
        className="w-full sm:w-auto"
      >
        Export as CSV
      </Button>
      <Button
        variant="outline"
        onClick={handleExportExcel}
        className="w-full sm:w-auto"
      >
        Export as Excel
      </Button>
    </div>
  );
}