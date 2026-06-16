import { useState, useEffect } from 'react';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { BarChart } from 'react-chartjs-2';
import { Chart as ChartJS, CategoryScale, LinearScale, PointElement, LineElement, Title, Tooltip, Legend, BarElement } from 'chart.js';
import { Button } from '@/components/ui/button';

ChartJS.register(CategoryScale, LinearScale, PointElement, LineElement, Title, Tooltip, Legend, BarElement);

export default function EvaluationDashboard() {
  const [stats, setStats] = useState({
    totalProducts: 0,
    avgConfidence: 0,
    duplicatesDetected: 0,
    timeSaved: 0,
    extractionsToday: 0,
    categoryDistribution: [] as { name: string; count: number }[],
  });

  useEffect(() => {
    // In a real app, we would fetch these stats from the backend API
    // For now, we use mock data
    setStats({
      totalProducts: 1245,
      avgConfidence: 92.5,
      duplicatesDetected: 87,
      timeSaved: 45, // in hours
      extractionsToday: 34,
      categoryDistribution: [
        { name: 'Beverages', count: 320 },
        { name: 'Food', count: 280 },
        { name: 'Personal Care', count: 190 },
        { name: 'Household', count: 160 },
        { name: 'Pharmaceuticals', count: 95 },
        { name: 'Electronics', count: 50 },
      ],
    });
  }, []);

  return (
    <div className="space-y-8">
      <header className="flex flex-col items-center gap-4">
        <h1 className="text-2xl font-bold text-gray-900">
          Evaluation Dashboard
        </h1>
        <p className="text-gray-600">
          Monitor the performance and impact of the AI-driven IMDB extraction system.
        </p>
      </header>

      <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-4">
        {/* Stat Cards */}
        <StatCard
          title="Total Products Processed"
          value={stats.totalProducts.toLocaleString()}
          icon="database"
          bgColor="bg-blue-50"
          textColor="text-blue-600"
        />
        <StatCard
          title="Average Confidence"
          value={`${stats.avgConfidence}%`}
          icon="percent"
          bgColor="bg-green-50"
          textColor="text-green-600"
        />
        <StatCard
          title="Duplicates Detected"
          value={stats.duplicatesDetected.toLocaleString()}
          icon="copy"
          bgColor="bg-yellow-50"
          textColor="text-yellow-600"
        />
        <StatCard
          title="Time Saved"
          value={`${stats.timeSaved} hrs`}
          icon="clock"
          bgColor="bg-purple-50"
          textColor="text-purple-600"
        />
      </div>

      <div className="grid gap-6">
        <div className="col-span-1">
          <Card>
            <CardHeader>
              <CardTitle>Extractions Today</CardTitle>
              <CardDescription>Monitoring daily usage</CardDescription>
            </CardHeader>
            <CardContent className="space-y-4">
              <div className="text-3xl font-bold text-gray-900">
                {stats.extractionsToday}
              </div>
              <Button variant="outline" size="sm">
                View Daily Report
              </Button>
            </CardContent>
          </Card>
        </div>
        <div className="col-span-2">
          <Card>
            <CardHeader>
              <CardTitle>Category Distribution</CardTitle>
              <CardDescription>Breakdown of processed products by category</CardDescription>
            </CardHeader>
            <CardContent>
              <BarChart
                data={{
                  labels: stats.categoryDistribution.map(item => item.name),
                  datasets: [{
                    label: 'Number of Products',
                    data: stats.categoryDistribution.map(item => item.count),
                    backgroundColor: 'rgba(59, 130, 246, 0.5)',
                    borderColor: 'rgba(59, 130, 246, 1)',
                    borderWidth: 1
                  }]
                }}
                options={{
                  responsive: true,
                  maintainAspectRatio: false,
                  plugins: {
                    legend: {
                      display: false,
                    },
                    title: {
                      display: false,
                    }
                  },
                  scales: {
                    y: {
                      beginAtZero: true,
                      ticks: {
                        precision: 0
                      }
                    }
                  }
                }}
              />
            </CardContent>
          </Card>
        </div>
      </div>

      <div className="flex justify-center mt-8">
        <Button
          onClick={() => {
            // In a real app, this might trigger a report generation or refresh
            alert('Refreshing data...');
          }}
        >
          Refresh Data
        </Button>
      </div>
    </div>
  );
}

function StatCard({
  title,
  value,
  icon,
  bgColor,
  textColor,
}: {
  title: string;
  value: string | number;
  icon: string;
  bgColor: string;
  textColor: string;
}) {
  return (
    <Card className={bgColor}>
      <CardContent className="flex flex-col items-center text-center space-y-3">
        <div className="flex h-10 w-10 items-center justify-center rounded-lg" style={{ backgroundColor: textColor.replace('text-', 'bg-') + '/20' }}>
          {/* We would use an actual icon component here, but for simplicity we use a placeholder */}
          <span className={textColor}>📊</span>
        </div>
        <h3 className={textColor + " font-semibold"}>
          {title}
        </h3>
        <p className="text-2xl font-bold text-gray-900">
          {value}
        </p>
      </CardContent>
    </Card>
  );
}