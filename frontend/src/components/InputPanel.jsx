export default function InputPanel({
    text,
    setText,
    setFile,
    onSubmit,
    loading,
}) {
    return (
        <div className="panel">
            <h2>Prompt Refinement</h2>

            <textarea
                placeholder="Enter text (optional)"
                value={text}
                onChange={(e) => setText(e.target.value)}
            />

            <input
                type="file"
                accept=".pdf,.docx,.png,.jpg,.jpeg"
                onChange={(e) => setFile(e.target.files[0])}
            />

            <button onClick={onSubmit} disabled={loading}>
                {loading ? "Processing..." : "Refine"}
            </button>
        </div>
    );
}