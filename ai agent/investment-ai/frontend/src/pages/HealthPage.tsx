import { StatusBadge } from "../components/StatusBadge";
import { useHealth } from "../hooks/useHealth";

export function HealthPage() {
  const { data, error, loading } = useHealth();
  const status = loading ? "loading" : error ? "offline" : data?.status ?? "offline";

  return (
    <div className="w-full rounded border border-slate-200 bg-white p-6 shadow-sm">
      <div className="flex flex-col gap-5 sm:flex-row sm:items-start sm:justify-between">
        <div>
          <h2 className="text-lg font-semibold text-ink">Project foundation</h2>
          <p className="mt-2 max-w-2xl text-sm leading-6 text-slate-600">
            Backend, frontend, configuration, database wiring, Docker, and health checks are ready
            for the next milestone.
          </p>
        </div>
        <StatusBadge status={status} />
      </div>

      <dl className="mt-6 grid gap-4 sm:grid-cols-3">
        <div className="rounded border border-slate-200 p-4">
          <dt className="text-sm text-slate-500">Service</dt>
          <dd className="mt-1 text-sm font-medium text-ink">{data?.service ?? "Waiting for API"}</dd>
        </div>
        <div className="rounded border border-slate-200 p-4">
          <dt className="text-sm text-slate-500">Environment</dt>
          <dd className="mt-1 text-sm font-medium text-ink">{data?.environment ?? "unknown"}</dd>
        </div>
        <div className="rounded border border-slate-200 p-4">
          <dt className="text-sm text-slate-500">Version</dt>
          <dd className="mt-1 text-sm font-medium text-ink">{data?.version ?? "unknown"}</dd>
        </div>
      </dl>

      {error ? <p className="mt-5 text-sm text-rose-700">{error}</p> : null}
    </div>
  );
}
