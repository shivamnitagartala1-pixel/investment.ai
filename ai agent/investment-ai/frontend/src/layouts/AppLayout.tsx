import type { PropsWithChildren } from "react";

export function AppLayout({ children }: PropsWithChildren) {
  return (
    <main className="min-h-screen bg-panel">
      <div className="mx-auto flex min-h-screen w-full max-w-6xl flex-col px-6 py-8">
        <header className="flex items-center justify-between border-b border-slate-200 pb-5">
          <div>
            <p className="text-sm font-medium uppercase tracking-wide text-slate-500">Milestone 1</p>
            <h1 className="mt-1 text-2xl font-semibold text-ink">Investment AI Research Platform</h1>
          </div>
        </header>
        <section className="flex flex-1 items-center py-10">{children}</section>
      </div>
    </main>
  );
}
