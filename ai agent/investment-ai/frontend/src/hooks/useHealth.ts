import { useEffect, useState } from "react";

import { getJson } from "../services/apiClient";

type HealthResponse = {
  status: "ok" | "degraded";
  service: string;
  environment: string;
  version: string;
  checks: Record<string, string>;
};

type HealthState = {
  data: HealthResponse | null;
  error: string | null;
  loading: boolean;
};

export function useHealth() {
  const [state, setState] = useState<HealthState>({
    data: null,
    error: null,
    loading: true,
  });

  useEffect(() => {
    const controller = new AbortController();

    getJson<HealthResponse>("/api/v1/health/live", controller.signal)
      .then((data) => setState({ data, error: null, loading: false }))
      .catch((error: Error) => {
        if (controller.signal.aborted) {
          return;
        }
        setState({ data: null, error: error.message, loading: false });
      });

    return () => controller.abort();
  }, []);

  return state;
}
