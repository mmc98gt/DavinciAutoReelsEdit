export const $ = (id) => document.getElementById(id);

export function escapeHtml(value) {
  return String(value ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

export function basename(path) {
  return String(path || "").split(/[\\/]/).pop();
}

export function formatSeconds(value) {
  const seconds = Number(value || 0);
  return `${seconds.toFixed(2)}s`;
}

export function confidenceTone(value) {
  const confidence = Number(value || 0);
  if (confidence >= 0.7) return "good";
  if (confidence >= 0.45) return "warn";
  return "bad";
}

export function toast(message, tone = "neutral") {
  const host = $("toastHost");
  const item = document.createElement("div");
  item.className = `toast ${tone}`;
  item.textContent = message;
  host.appendChild(item);
  window.setTimeout(() => item.remove(), 4200);
}

