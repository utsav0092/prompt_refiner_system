export default function OutputViewer({ data }) {
    if (!data) return null;

    return (
        <div className="panel output">
            <h3>Refined Output</h3>
            <pre>{JSON.stringify(data, null, 2)}</pre>
        </div>
    );
}