import { Hero } from '@/components/hero';
import { Features } from '@/components/features';
import { DemoWorkflow } from '@/components/demo-workflow';
import { CallToAction } from '@/components/call-to-action';

export default function Home() {
  return (
    <main className="space-y-12">
      <Hero />
      <Features />
      <DemoWorkflow />
      <CallToAction />
    </main>
  );
}