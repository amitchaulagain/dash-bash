export function parseCommaSeparated(text) {
  return (text || '')
    .split(',')
    .map(item => item.trim())
    .filter(Boolean);
}

export function arrayToCommaSeparated(arr) {
  return Array.isArray(arr) ? arr.join(', ') : '';
}

export function validateConfig(config, keywordsText) {
  if (!config.user.agreement_accepted) {
    alert('Please accept the terms and conditions');
    return false;
  }
  if ((keywordsText || '').trim() === '') {
    alert('Please add at least one keyword');
    return false;
  }
  return true;
}

export function downloadJson(filename, data) {
  const dataStr = JSON.stringify(data, null, 2);
  const dataBlob = new Blob([dataStr], { type: 'application/json' });
  const url = URL.createObjectURL(dataBlob);
  const link = document.createElement('a');
  link.href = url;
  link.download = filename;
  link.click();
}

// Stats helpers
export function computeJobsToday(jobs) {
  const today = new Date().toDateString();
  return (jobs || []).filter(job => new Date(job.posted_date).toDateString() === today).length;
}

export function computeAvgSalary(jobs) {
  const salaries = (jobs || [])
    .filter(job => job.salary)
    .map(job => parseInt(String(job.salary).replace(/\D/g, '')))
    .filter(num => Number.isFinite(num));
  return salaries.length ? Math.round(salaries.reduce((a, b) => a + b, 0) / salaries.length) : 0;
}

export function countRemoteJobs(jobs) {
  return (jobs || []).filter(job => job.remote || job.location?.toLowerCase().includes('remote')).length;
}

export function computeResponseRate(applied) {
  const responded = (applied || []).filter(app => app.status !== 'pending').length;
  return (applied || []).length ? Math.round((responded / (applied || []).length) * 100) : 0;
}

export function countInterviews(applied) {
  return (applied || []).filter(app => app.status === 'interview').length;
}

export function countAppliedThisWeek(applied) {
  const weekAgo = new Date();
  weekAgo.setDate(weekAgo.getDate() - 7);
  return (applied || []).filter(app => new Date(app.applied_date) > weekAgo).length;
} 