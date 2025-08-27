async function fetchJSON(url, options = {}) {
  const response = await fetch(url, options);
  return response.json();
}

export function getConfig() {
  return fetchJSON('/api/config');
}

export function postConfig(payload) {
  return fetchJSON('/api/config', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload)
  });
}

export function getStatus() {
  return fetchJSON('/api/status');
}

export function getJobs() {
  return fetchJSON('/api/jobs');
}

export function getApplied() {
  return fetchJSON('/api/applied');
}

export function getLogs() {
  return fetchJSON('/api/logs');
}

export function deleteData(dataType) {
  return fetchJSON(`/api/data?data_type=${encodeURIComponent(dataType)}`, { method: 'DELETE' });
}

export function postStart(platform = 'seek') {
  return fetchJSON('/api/start', { 
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ platform })
  });
}

export function postStop() {
  return fetchJSON('/api/stop', { method: 'POST' });
}

export function postForceStop() {
  return fetchJSON('/api/force-stop', { method: 'POST' });
}

export function postApply(jobId) {
  return fetchJSON('/api/apply', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ job_id: jobId })
  });
}

export async function uploadResume(file) {
  const formData = new FormData();
  formData.append('resume', file);

  const response = await fetch('/api/upload-resume', {
    method: 'POST',
    body: formData
  });

  return response.json();
}

export function postResetConfig() {
  return fetchJSON('/api/config/reset', { method: 'POST' });
} 