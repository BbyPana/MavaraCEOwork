import type { Metadata } from 'next';
import './globals.css';

export const metadata: Metadata = {
  title: 'MHOpen — Menstrual Health Research API',
  description: 'Open-access API platform for querying menstrual health research with plain language',
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body className="min-h-screen bg-gray-50 text-gray-900">
        <nav className="bg-white border-b border-gray-200 px-6 py-4">
          <div className="max-w-6xl mx-auto flex items-center justify-between">
            <a href="/" className="text-xl font-bold text-primary-700">MHOpen</a>
            <div className="flex gap-6 text-sm">
              <a href="/" className="hover:text-primary-600">Home</a>
              <a href="/register" className="hover:text-primary-600">Register</a>
              <a href="/docs" className="hover:text-primary-600">API Docs</a>
              <a href="/hackathon" className="hover:text-primary-600">Hackathon</a>
            </div>
          </div>
        </nav>
        <main className="max-w-6xl mx-auto px-6 py-10">{children}</main>
        <footer className="border-t border-gray-200 px-6 py-6 text-center text-sm text-gray-500">
          MHOpen — Open menstrual health research for everyone
        </footer>
      </body>
    </html>
  );
}
