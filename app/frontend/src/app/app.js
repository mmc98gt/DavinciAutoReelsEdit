import { apiClient } from "./api.js";
import { $, toast } from "./dom.js";
import {
  renderAll,
  renderProjectState,
  setJobId,
  setJobState,
  setStatus,
  switchView,
} from "./render.js";
import { setBusy, setProject, setResult, state } from "./state.js";

function projectFromForm() {
  const now = new Date().toISOString();
  return {
    schema_version: "0.1",
    name: $("projectName").value,
    paths: {
      root_path: $("rootPath").value,
      raw_video_folder: $("rawVideoFolder").value,
      main_audio_file: $("mainAudioFile").value,
      music_file: null,
    },
    timeline: {
      fps: Number($("fps").value || 30),
      resolution: $("resolution").value,
      duration_mode: "audio",
      platform_preset: "reels",
    },
    providers: {
      provider_policy: $("providerPolicy").value,
      privacy: $("privacy").value,
      transcription: "local_sidecar_transcriber",
      scene_detection: "local_basic_scene_detector",
      transcription_model: $("transcriptionModel").value,
      vision_model: $("visionModel").value,
      text_embedding_model: "",
      image_embedding_model: "",
      cloud_provider: $("cloudProvider").value,
      cloud_base_url: $("cloudBaseUrl").value,
      cloud_api_key: $("cloudApiKey").value,
    },
    created_at: state.project?.created_at || now,
    updated_at: now,
  };
}

function fillForm(project) {
  setProject(project);
  $("projectName").value = project.name || "";
  $("rootPath").value = project.paths?.root_path || "";
  $("rawVideoFolder").value = project.paths?.raw_video_folder || "";
  $("mainAudioFile").value = project.paths?.main_audio_file || "";
  $("fps").value = project.timeline?.fps || 30;
  $("resolution").value = project.timeline?.resolution || "1080x1920";
  $("providerPolicy").value = project.providers?.provider_policy || "local";
  $("privacy").value = project.providers?.privacy || "local_only";
  $("transcriptionModel").value = project.providers?.transcription_model || "sidecar-text";
  $("visionModel").value = project.providers?.vision_model || "basic-scenes";
  $("cloudProvider").value = project.providers?.cloud_provider || "";
  $("cloudBaseUrl").value = project.providers?.cloud_base_url || "";
  $("cloudApiKey").value = project.providers?.cloud_api_key || "";
  renderAll();
}

async function createOrSaveProject() {
  try {
    setStatus("Guardando proyecto...");
    const project = projectFromForm();
    const saved = state.project
      ? await apiClient.saveProject(project)
      : await apiClient.createProject({ name: project.name, root_path: project.paths.root_path });
    const merged = state.project ? saved : { ...saved, paths: project.paths, timeline: project.timeline, providers: project.providers };
    const finalProject = await apiClient.saveProject(merged);
    fillForm(finalProject);
    setStatus("Proyecto guardado.");
    toast("Proyecto guardado", "good");
  } catch (error) {
    setStatus(error.message);
    toast(error.message, "bad");
  }
}

async function loadLastProject() {
  try {
    const project = await apiClient.lastProject();
    if (!project) {
      setStatus("No hay ultimo proyecto.");
      toast("No hay ultimo proyecto", "neutral");
      return;
    }
    fillForm(project);
    switchView("project");
    setStatus("Proyecto abierto.");
    toast("Proyecto abierto", "good");
  } catch (error) {
    setStatus(error.message);
    toast(error.message, "bad");
  }
}

async function runAnalysis() {
  if (state.busy) return;
  try {
    setBusy(true);
    renderAll();
    switchView("analysis");
    setJobState("Corriendo", "warn", 28);
    setStatus("Analizando medios, audio y escenas...");
    const project = projectFromForm();
    const result = await apiClient.analyze(project);
    fillForm(project);
    setResult(result);
    setJobId(`Job ${result.queue_job_id || result.job_id}`);
    setJobState("Completado", "good", 100);
    setStatus("Analisis completado.");
    renderAll();
    switchView("preview");
    toast("Analisis completado", "good");
  } catch (error) {
    setJobState("Error", "bad", 100);
    setStatus(error.message);
    toast(error.message, "bad");
  } finally {
    setBusy(false);
    renderAll();
  }
}

async function pickPath(kind, targetId) {
  try {
    const button = document.querySelector(`.path-picker[data-target="${targetId}"]`);
    if (button) button.disabled = true;
    const result = await apiClient.pickPath(kind);
    if (result.path) {
      $(targetId).value = result.path;
      renderProjectState();
      toast("Ruta seleccionada", "good");
    }
  } catch (error) {
    toast(`No se pudo abrir el selector: ${error.message}`, "bad");
  } finally {
    const button = document.querySelector(`.path-picker[data-target="${targetId}"]`);
    if (button) button.disabled = false;
  }
}

function bindEvents() {
  document.querySelectorAll(".step-button").forEach((button) => {
    button.addEventListener("click", () => switchView(button.dataset.view));
  });
  [
    "projectName",
    "rootPath",
    "rawVideoFolder",
    "mainAudioFile",
    "fps",
    "resolution",
    "providerPolicy",
    "privacy",
    "transcriptionModel",
    "visionModel",
    "cloudProvider",
    "cloudBaseUrl",
    "cloudApiKey",
  ].forEach((id) => {
    $(id).addEventListener("input", renderProjectState);
    $(id).addEventListener("change", renderProjectState);
  });
  document.querySelectorAll(".path-picker").forEach((button) => {
    button.addEventListener("click", () => pickPath(button.dataset.kind, button.dataset.target));
  });
  $("createProject").addEventListener("click", createOrSaveProject);
  $("loadLast").addEventListener("click", loadLastProject);
  $("runAnalysis").addEventListener("click", runAnalysis);
  $("runAnalysisTop").addEventListener("click", runAnalysis);
  document.addEventListener("click", async (event) => {
    const button = event.target.closest(".copy-path");
    if (!button) return;
    try {
      await navigator.clipboard.writeText(button.dataset.path || "");
      toast("Ruta copiada", "good");
    } catch {
      toast("No se pudo copiar la ruta", "bad");
    }
  });
}

async function init() {
  bindEvents();
  renderAll();
  setJobState("Esperando", "neutral", 0);
  try {
    const health = await apiClient.health();
    $("health").textContent = `${health.app} · ${health.status}`;
  } catch (error) {
    $("health").textContent = error.message;
  }
}

init();
