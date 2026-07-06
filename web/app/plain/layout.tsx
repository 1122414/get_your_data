import { ReactNode } from 'react';

export default function PlainLayout({ children }: { children: ReactNode }) {
  return (
    <div className="flex min-h-screen">
      <main className="flex-1 p-6 bg-[var(--background)]">{children}</main>
    </div>
  );
}
