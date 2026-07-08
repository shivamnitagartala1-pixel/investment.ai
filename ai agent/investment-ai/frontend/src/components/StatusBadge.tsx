type StatusBadgeProps = {
  status: "ok" | "degraded" | "loading" | "offline";
};

const styles: Record<StatusBadgeProps["status"], string> = {
  ok: "bg-emerald-50 text-emerald-700 ring-emerald-200",
  degraded: "bg-amber-50 text-amber-700 ring-amber-200",
  loading: "bg-slate-50 text-slate-600 ring-slate-200",
  offline: "bg-rose-50 text-rose-700 ring-rose-200",
};

export function StatusBadge({ status }: StatusBadgeProps) {
  return (
    <span className={`inline-flex rounded px-2.5 py-1 text-sm font-medium ring-1 ${styles[status]}`}>
      {status}
    </span>
  );
}
