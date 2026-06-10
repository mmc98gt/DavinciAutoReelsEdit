import { $, basename, confidenceTone, escapeHtml, formatSeconds } from "./dom.js";
import { state } from "./state.js";

export function renderAll() {
  renderSteps();
  renderProjectState();
  renderMedia();
  renderTranscript();
  renderTimeline();
  renderExports();
}

export function switchView(viewId) {
  state.currentView = viewId;
  document.querySelectorAll(".view").forEach((view) => {
    view.classList.toggle("active", view.id === viewId);
  });
  document.querySelectorAll(".step-button").forEach((button) => {
    button.classList.toggle("active", button.dataset.view === viewId);
  });
}

export function renderProjectState() {
  const project = state.project;
  $("saveState").textContent = project ? "Proyecto guardado" : "Sin proyecto";
  $("saveState").className = `status-pill ${project ? "good" : "neutral"}`;
  updatePathHints();
}

export function renderSteps() {
  const result = state.result;
  const project = state.project;
  const items = result?.inventory?.items || [];
  const edits = result?.plan?.video_edits || [];
  const exports = result?.exports || [];
  $("stepProject").textContent = project ? "Configurado" : "Pendiente";
  $("stepMedia").textContent = items.length ? `${items.length} archivos` : "Sin analizar";
  $("stepAnalysis").textContent = state.busy ? "Corriendo" : result ? "Completado" : "Listo";
  $("stepPreview").textContent = edits.length ? `${edits.length} cortes` : "Sin plan";
  $("stepExports").textContent = exports.some((entry) => entry.status === "success") ? "Listo" : "Pendiente";
}

export function renderMedia() {
  const items = state.result?.inventory?.items || [];
  const visuals = state.result?.visuals || [];
  const sceneCount = visuals.reduce((count, visual) => count + (visual.scenes?.length || 0), 0);
  $("mediaSummary").textContent = items.length ? `${items.length} medios · ${sceneCount} escenas` : "Sin datos";
  $("mediaSummary").className = `status-pill ${items.length ? "good" : "neutral"}`;
  $("mediaPanel").innerHTML = items.length
    ? [
        statCard("Archivos", items.length, "Detectados en la carpeta de brutos"),
        statCard("Escenas", sceneCount, "Generadas por el analizador local"),
        ...items.map(mediaCard),
        ...visuals.flatMap((visual) => (visual.scenes || []).map((scene) => sceneCard(visual, scene))),
      ].join("")
    : emptyState("Sin medios analizados", "Ejecuta el analisis para ver archivos, escenas y miniaturas.");
}

export function renderTranscript() {
  const segments = state.result?.audio?.segments || [];
  $("transcriptPanel").innerHTML = segments.length
    ? segments.map((segment) => `
        <article class="surface transcript-card">
          <div class="card-title">
            <h3>${escapeHtml(segment.id)}</h3>
            <span class="status-pill neutral">${formatSeconds(segment.start_sec)} - ${formatSeconds(segment.end_sec)}</span>
          </div>
          <p>${escapeHtml(segment.text)}</p>
          <div class="tag-row">${(segment.keywords || []).map((keyword) => `<span>${escapeHtml(keyword)}</span>`).join("")}</div>
        </article>
      `).join("")
    : emptyState("Sin transcripcion", "El analisis mostrara aqui los segmentos de audio.");
}

export function renderTimeline() {
  const edits = state.result?.plan?.video_edits || [];
  $("previewSummary").textContent = edits.length ? `${edits.length} decisiones` : "Sin plan";
  $("previewSummary").className = `status-pill ${edits.length ? "good" : "neutral"}`;
  $("timeline").innerHTML = edits.length
    ? edits.map((edit, index) => timelineCard(edit, index)).join("")
    : emptyState("Sin preview", "Cuando el planner termine, la propuesta aparecera aqui.");
}

export function renderExports() {
  const exports = state.result?.exports || [];
  const warnings = state.result?.warnings || [];
  const successCount = exports.filter((entry) => entry.status === "success").length;
  $("exportSummary").textContent = exports.length ? `${successCount}/${exports.length} listos` : "Pendiente";
  $("exportSummary").className = `status-pill ${successCount ? "good" : "neutral"}`;
  $("exportsPanel").innerHTML = exports.length
    ? exports.map(exportCard).join("")
    : emptyState("Sin exports", "JSON y FCPXML apareceran aqui despues del analisis.");
  $("warningsPanel").innerHTML = warnings.length
    ? warnings.map((warning) => `<article class="surface warning-card"><strong>Aviso</strong><p>${escapeHtml(warning)}</p></article>`).join("")
    : "";
}

export function setJobState(label, tone = "neutral", progress = 0) {
  $("jobState").textContent = label;
  $("jobState").className = `status-pill ${tone}`;
  $("progressBar").style.width = `${Math.max(0, Math.min(100, progress))}%`;
}

export function setStatus(message) {
  $("status").textContent = message;
}

export function setJobId(value) {
  $("jobId").textContent = value || "Sin job activo";
}

function updatePathHints() {
  document.querySelectorAll(".path-field").forEach((field) => {
    const input = $(field.dataset.pathFor);
    field.classList.toggle("filled", Boolean(input?.value?.trim()));
  });
}

function statCard(label, value, detail) {
  return `
    <article class="surface stat-card">
      <span>${escapeHtml(label)}</span>
      <strong>${escapeHtml(value)}</strong>
      <small>${escapeHtml(detail)}</small>
    </article>
  `;
}

function mediaCard(item) {
  const tone = item.status === "error" ? "bad" : "good";
  return `
    <article class="surface media-card">
      <div class="file-glyph">${escapeHtml((item.media_type || "?").slice(0, 1).toUpperCase())}</div>
      <div>
        <h3>${escapeHtml(basename(item.path))}</h3>
        <p class="muted">${escapeHtml(item.path)}</p>
        <div class="tag-row">
          <span>${escapeHtml(item.media_type)}</span>
          <span>${item.duration_sec ? formatSeconds(item.duration_sec) : "duracion pendiente"}</span>
          <span>${escapeHtml(item.resolution || "sin resolucion")}</span>
        </div>
      </div>
      <span class="status-pill ${tone}">${escapeHtml(item.status)}</span>
    </article>
  `;
}

function sceneCard(visual, scene) {
  const thumb = scene.assets?.thumbnail
    ? `<img src="/api/files?path=${encodeURIComponent(scene.assets.thumbnail)}" alt="" loading="lazy" />`
    : `<span>${escapeHtml(scene.scene_id.slice(-3))}</span>`;
  return `
    <article class="surface scene-card">
      <div class="thumb">${thumb}</div>
      <div>
        <h3>${escapeHtml(scene.scene_id)}</h3>
        <p>${escapeHtml(scene.caption)}</p>
        <p class="muted">${escapeHtml(basename(visual.source_file))} · ${formatSeconds(scene.start_sec)} - ${formatSeconds(scene.end_sec)}</p>
      </div>
    </article>
  `;
}

function timelineCard(edit, index) {
  const tone = confidenceTone(edit.confidence);
  const alternatives = (edit.alternatives || []).map((item) => `<span>${escapeHtml(item)}</span>`).join("");
  return `
    <article class="surface timeline-card">
      <div class="timeline-marker">${index + 1}</div>
      <div class="timeline-body">
        <div class="card-title">
          <h3>${escapeHtml(edit.segment_id)} · ${escapeHtml(basename(edit.source_file))}</h3>
          <span class="status-pill ${tone}">${Math.round(Number(edit.confidence || 0) * 100)}%</span>
        </div>
        <div class="timeline-bars">
          <span style="width:${timelineWidth(edit)}%"></span>
        </div>
        <p>${escapeHtml(edit.reason)}</p>
        <div class="split-meta">
          <span>Timeline ${formatSeconds(edit.record_in_sec)} - ${formatSeconds(edit.record_out_sec)}</span>
          <span>Fuente ${formatSeconds(edit.source_in_sec)} - ${formatSeconds(edit.source_out_sec)}</span>
        </div>
        <div class="tag-row">${alternatives || "<span>Sin alternativas</span>"}</div>
      </div>
    </article>
  `;
}

function timelineWidth(edit) {
  const duration = Math.max(0.1, Number(edit.record_out_sec || 0) - Number(edit.record_in_sec || 0));
  return Math.max(18, Math.min(100, duration * 18));
}

function exportCard(entry) {
  const tone = entry.status === "success" ? "good" : "bad";
  const output = entry.output_path || "sin archivo";
  return `
    <article class="surface export-card">
      <div>
        <h3>${escapeHtml(entry.target).toUpperCase()}</h3>
        <p class="muted">${escapeHtml(output)}</p>
      </div>
      <span class="status-pill ${tone}">${escapeHtml(entry.status)}</span>
      <button class="ghost-button copy-path" data-path="${escapeHtml(output)}">Copiar ruta</button>
    </article>
  `;
}

function emptyState(title, detail) {
  return `
    <article class="surface empty-state">
      <strong>${escapeHtml(title)}</strong>
      <p>${escapeHtml(detail)}</p>
    </article>
  `;
}

