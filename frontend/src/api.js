const API_BASE_URL = "http://localhost:8000/api";

export const sendMessage = async (sessionId, message) => {
  try {
    const response = await fetch(`${API_BASE_URL}/chat`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ session_id: sessionId, message }),
    });
    return await response.json();
  } catch (error) {
    console.error("Error sending message:", error);
    return { response: "Error connecting to server." };
  }
};

export const getDownloadUrl = (sessionId) => {
  return `${API_BASE_URL}/download-sanction?session_id=${sessionId}`;
};
