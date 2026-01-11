const API_BASE = "http://127.0.0.1:8000";

export async function refinePrompt({ text, file }) {
  const formData = new FormData();

  if (text) formData.append("text", text);
  if (file) formData.append("file", file);

  const response = await fetch(`${API_BASE}/refine`, {
    method: "POST",
    body: formData,
  });

  return response.json();
}