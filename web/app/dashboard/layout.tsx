import { ReactNode } from 'react';

export default function DashboardLayout({ children }: { children: ReactNode }) {
  return (
    <div className="flex min-h-screen">
      <div className="flex-1 flex flex-col">
        <header className="h-14 border-b border-gray-200 bg-white flex items-center px-6 justify-between">
          <span className="text-sm text-gray-500">AI Agent 前沿情报</span>
          <span className="text-sm text-gray-400">{new Date().toLocaleDateString('zh-CN')}</span>
        </header>
        <main className="flex-1 p-6 bg-[var(--background)]">{children}</main>
      </div>
    </div>
  );
}
