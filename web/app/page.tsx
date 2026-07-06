'use client';

import { useEffect, useState } from 'react';
import Link from 'next/link';
import { usePathname } from 'next/navigation';

interface DailySummary {
  date: string;
  top3: any[];
  trends: any[];
  action: any;
  candidates: any[];
  stats: any;
}

const nav = [
  { href: '/', label: '今日情报' },
  { href: '/library', label: '信息库' },
  { href: '/goals', label: '目标配置' },
  { href: '/sources', label: '信息源' },
  { href: '/logs', label: '任务日志' },
];

function Sidebar() {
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

export default function Home() {
  const [data, setData] = useState<DailySummary | null>(null);

  useEffect(() => {
    fetch('/api/daily?date=' + new Date().toISOString().slice(0, 10))
      .then((r) => r.json())
      .then(setData);
  }, []);

  return (
    <div className="flex min-h-screen">
      <Sidebar />
      <div className="flex-1 flex flex-col">
        <header className="h-14 border-b border-gray-200 bg-white flex items-center px-6 justify-between">
          <span className="text-sm text-gray-500">AI Agent 前沿情报</span>
          <span className="text-sm text-gray-400">{new Date().toLocaleDateString('zh-CN')}</span>
        </header>
        <main className="flex-1 p-6 bg-[var(--background)]">
          <h1 className="text-2xl font-semibold mb-2">今日情报</h1>
          <p className="text-sm text-gray-500 mb-6">目标：AI Agent 前沿情报</p>

          {!data && <p className="text-gray-500">加载中...</p>}

          {data && (
            <div className="space-y-6">
              <section>
                <h2 className="text-lg font-medium mb-3">🔥 3 条高价值信息</h2>
                <div className="grid gap-4">
                  {data.top3.map((card: any) => (
                    <Card key={card.id} data={card} />
                  ))}
                </div>
              </section>

              <section>
                <h2 className="text-lg font-medium mb-3">📈 2 个趋势判断</h2>
                <div className="grid gap-4">
                  {data.trends.map((trend: any) => (
                    <div key={trend.id} className="p-4 bg-white rounded border border-gray-200">
                      <p className="font-medium">{trend.title}</p>
                      <p className="text-sm text-gray-600 mt-1">{trend.summary}</p>
                    </div>
                  ))}
                </div>
              </section>

              <section>
                <h2 className="text-lg font-medium mb-3">🎯 1 个行动建议</h2>
                {data.action && (
                  <div className="p-4 bg-white rounded border border-gray-200">
                    <p className="font-medium">{data.action.title}</p>
                    <p className="text-sm text-gray-600 mt-1">{data.action.suggestion}</p>
                  </div>
                )}
              </section>

              <section>
                <h2 className="text-lg font-medium mb-3">📝 候选信息</h2>
                <div className="grid gap-4">
                  {data.candidates.map((card: any) => (
                    <Card key={card.id} data={card} />
                  ))}
                </div>
              </section>

              <section>
                <h2 className="text-lg font-medium mb-3">📊 采集统计</h2>
                <pre className="p-4 bg-white rounded border border-gray-200 text-sm overflow-auto">
                  {JSON.stringify(data.stats, null, 2)}
                </pre>
              </section>
            </div>
          )}
        </main>
      </div>
    </div>
  );
}

function Card({ data }: { data: any }) {
  return (
    <div className="p-4 bg-white rounded border border-gray-200">
      <div className="flex items-center gap-2 text-xs text-gray-500 mb-2">
        <span className="px-2 py-0.5 bg-gray-100 rounded">{data.source_type}</span>
        <span>{data.source_name}</span>
        <span>score: {data.final_score}</span>
      </div>
      <h3 className="font-medium text-base mb-1">{data.title}</h3>
      <p className="text-sm text-gray-600 mb-2">{data.summary}</p>
      <a href={data.source_url} target="_blank" rel="noreferrer" className="text-sm text-blue-600 hover:underline">
        原始链接
      </a>
    </div>
  );
}
