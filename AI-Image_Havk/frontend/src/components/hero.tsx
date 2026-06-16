import { Button } from '@/components/ui/button';

export function Hero() {
  return (
    <section className="relative bg-gray-50 pt-20 pb-24">
      <div className="mx-auto max-w-7xl px-6 lg:px-8">
        <div className="mx-auto max-w-2xl text-center">
          <h1 className="mt-2 text-4xl font-extrabold tracking-tight text-gray-900 sm:text-5xl">
            AI-Driven Image-to-Item Master Data Tool
          </h1>
          <p className="mt-6 text-base text-gray-600">
            Upload product images and automatically extract Item Master Database attributes using advanced AI.
          </p>
          <div className="mt-10 flex items-center justify-center gap-6">
            <Button
              className="bg-primary-600 hover:bg-primary-700 px-8 py-3 text-sm font-medium"
            >
              Get Started
            </Button>
            <Button
              variant="outline"
              className="px-8 py-3 text-sm font-medium"
            >
              Watch Demo
            </Button>
          </div>
        </div>
      </div>
    </section>
  );
}