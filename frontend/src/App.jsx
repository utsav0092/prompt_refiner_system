import { useState } from "react";
import { refinePrompt } from "./api/client";
import InputPanel from "./components/InputPanel";
import OutputViewer from "./components/OutputViewer";
import ErrorBanner from "./components/ErrorBanner";

export default function App() {
  const [text, setText] = useState("");
  const [file, setFile] = useState(null);
  const [response, setResponse] = useState(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const handleSubmit = async () => {
    setLoading(true);
    setError("");
    setResponse(null);

    try {
      const result = await refinePrompt({ text, file });

      if (result.status === "rejected") {
        setError(result.reason);
      } else {
        setResponse(result.data);
      }
    } catch (e) {
      setError("Failed to connect to backend");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container">
      <InputPanel
        text={text}
        setText={setText}
        setFile={setFile}
        onSubmit={handleSubmit}
        loading={loading}
      />

      <ErrorBanner message={error} />
      <OutputViewer data={response} />
    </div>
  );
}