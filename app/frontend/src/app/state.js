export const state = {
  project: null,
  result: null,
  currentView: "project",
  busy: false,
};

export function setProject(project) {
  state.project = project;
}

export function setResult(result) {
  state.result = result;
}

export function setBusy(value) {
  state.busy = value;
}

