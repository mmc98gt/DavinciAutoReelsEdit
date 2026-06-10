export async function api(path, options = {}) {
  const response = await fetch(path, {
    headers: { "content-type": "application/json" },
    ...options,
  });
  const contentType = response.headers.get("content-type") || "";
  const data = contentType.includes("application/json")
    ? await response.json()
    : { detail: await response.text() };
  if (!response.ok) {
    throw new Error(data.detail || `Error de API (${response.status})`);
  }
  return data;
}

export const apiClient = {
  health: () => api("/api/health"),
  lastProject: () => api("/api/projects/last"),
  createProject: (payload) =>
    api("/api/projects", { method: "POST", body: JSON.stringify(payload) }),
  saveProject: (project) =>
    api("/api/projects", { method: "PUT", body: JSON.stringify(project) }),
  analyze: (project) =>
    api("/api/jobs/analyze", { method: "POST", body: JSON.stringify({ project }) }),
  pickPath: (kind) => api(`/api/dialog/path?kind=${encodeURIComponent(kind)}`),
};
