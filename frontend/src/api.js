const API_URL = (import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000').replace(/\\/$/, '');

export async function api(path, options = {}, token = null) {
  const headers = { ...(options.body ? { 'Content-Type': 'application/json' } : {}), ...(options.headers || {}) };
  if (token) headers.Authorization = `Bearer ${token}`;
  let response;
  try {
    response = await fetch(`${API_URL}${path}`, { ...options, headers });
  } catch {
    throw new Error(`Não foi possível conectar à API em ${API_URL}. Confira se o back-end está iniciado.`);
  }
  const text = await response.text();
  let data = null;
  try { data = text ? JSON.parse(text) : null; } catch { data = text; }
  if (!response.ok) {
    const detail = data?.detail;
    const message = Array.isArray(detail) ? detail.map(e => `${e.loc?.slice(-1)[0] || 'Campo'}: ${e.msg}`).join(' | ') : (detail || `Erro HTTP ${response.status}`);
    throw new Error(message);
  }
  return data;
}
