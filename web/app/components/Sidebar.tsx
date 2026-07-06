'use client';

import Link from 'next/link';
import { usePathname } from 'next/navigation';

const nav = [
  { href: '/', label: '今日情报' },
  { href: '/library', label: '信息库' },
  { href: '/goals', label: '目标配置' },
  { href: '/sources', label: '信息源' },
  { href: '/logs', label: '任务日志' },
];

export default function Sidebar() {
  const pathname = usePathname();

  return (
    <aside className="w-56 h-screen border-r border-gray-200 bg-white sticky top-0 flex flex-col">
      <div className="p-4 border-b border-gray-200">
        <h1 className="font-semibold text-base">get_your_data</h1>
        <p className="text-xs text-gray-500 mt-1">定向情报工作台</p>
      </div>
      <nav className="flex-1 p-2 space-y-1">
        {nav.map((item) => (
          <Link
            key={item.href}
            href={item.href}
            className={`block px-3 py-2 rounded text-sm ${
              pathname === item.href
                ? 'bg-gray-100 text-gray-900 font-medium'
                : 'text-gray-600 hover:bg-gray-50'
            }`}
          >
            {item.label}
          </Link>
        ))}
      </nav>
    </aside>
  );
}
