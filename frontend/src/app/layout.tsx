import type { ReactNode } from 'react';
import './globals.css';

export const metadata = {
  title: 'Todo App',
  description: 'A full-stack todo application',
};

export default function RootLayout({
  children,
}: {
  children: ReactNode;
}) {
  return (
    <html lang="en">
      <body className="bg-gray-50 min-h-screen">
        <div className="container mx-auto px-4 py-8">
          {children}
        </div>
      </body>
    </html>
  );
}