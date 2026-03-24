const API_BASE_URL = 'http://localhost:8000';

const getHeaders = () => {
  const token = localStorage.getItem('access_token');
  return {
    'Content-Type': 'application/json',
    ...(token ? { 'Authorization': `Bearer ${token}` } : {})
  };
};

export async function login(username, password) {
  const params = new URLSearchParams();
  params.append('username', username);
  params.append('password', password);

  const response = await fetch(`${API_BASE_URL}/token`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: params
  });
  if (!response.ok) throw new Error('Login failed');
  return response.json();
}

export async function fetchDevices() {
  const response = await fetch(`${API_BASE_URL}/devices/`, {
    headers: getHeaders()
  });
  if (!response.ok) {
    if (response.status === 401) throw new Error('Unauthorized');
    throw new Error('Network response was not ok');
  }
  return response.json();
}

export async function addDevice(deviceData) {
  const response = await fetch(`${API_BASE_URL}/devices/`, {
    method: 'POST',
    headers: getHeaders(),
    body: JSON.stringify(deviceData)
  });
  if (!response.ok) throw new Error('Failed to add device');
  return response.json();
}

export async function addTuyaDevice(deviceData) {
  const response = await fetch(`${API_BASE_URL}/devices/tuya`, {
    method: 'POST',
    headers: getHeaders(),
    body: JSON.stringify(deviceData)
  });
  if (!response.ok) throw new Error('Failed to add Tuya device');
  return response.json();
}

export async function triggerDevice(deviceId, state) {
  const response = await fetch(`${API_BASE_URL}/devices/${deviceId}/command`, {
    method: 'POST',
    headers: getHeaders(),
    body: JSON.stringify({ state })
  });
  if (!response.ok) {
    throw new Error('Failed to toggle device');
  }
  return response.json();
}

export async function fetchScenes() {
  const response = await fetch(`${API_BASE_URL}/scenes/`, {
    headers: getHeaders()
  });
  if (!response.ok) throw new Error('Network response was not ok');
  return response.json();
}

export async function triggerScene(sceneId) {
  const response = await fetch(`${API_BASE_URL}/scenes/${sceneId}/trigger`, {
    method: 'POST',
    headers: getHeaders()
  });
  if (!response.ok) throw new Error('Scene trigger failed');
  return response.json();
}
