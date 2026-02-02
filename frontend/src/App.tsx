import { useState } from 'react'
import { DEFAULT_PROMPT } from './config/prompts'
import './App.css'

function App() {
  const [file, setFile] = useState<File | null>(null);
  const [uploadResponse, setUploadResponse] = useState<any>(null);

  const handleFileChange = (event: React.ChangeEvent<HTMLInputElement>) => {
    if (event.target.files) {
      setFile(event.target.files[0]);
    }
  };

  const handleUpload = async () => {
    if (!file) {
      alert("Please select a file first.");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);
    formData.append("system_prompt", DEFAULT_PROMPT);

    try {
      const response = await fetch("http://127.0.0.1:8000/upload", {
        method: "POST",
        body: formData,
      });
      const data = await response.json();
      setUploadResponse(data);
    } catch (error) {
      console.error("Error uploading file:", error);
      alert("Failed to upload file.");
    }
  };

  return (
    <div className="App">
      <h1>DocExtract</h1>
      <div className="card">
        <input type="file" onChange={handleFileChange} />
        <button onClick={handleUpload}>
          Upload Document
        </button>
      </div>

      {uploadResponse && (
        <div className="results">
          <h2>Extraction Results</h2>

          {uploadResponse.extracted_data.test_cases && uploadResponse.extracted_data.test_cases.length > 0 ? (
            <div className="test-cases">
              <h3>Generated Test Cases</h3>
              <div className="table-wrapper">
                <table>
                  <thead>
                    <tr>
                      <th>TC ID</th>
                      <th>BRD #</th>
                      <th>Summary</th>
                      <th>Preconditions</th>
                      <th>Steps</th>
                      <th>Data</th>
                      <th>Expected Result</th>
                      <th>Type</th>
                      <th>Auto</th>
                    </tr>
                  </thead>
                  <tbody>
                    {uploadResponse.extracted_data.test_cases.map((tc: any, index: number) => (
                      <tr key={tc.TestCaseID || index}>
                        <td>{tc.TestCaseID}</td>
                        <td className="brd-id">{tc["BRD#"]}</td>
                        <td>{tc.RequirementSummary}</td>
                        <td>{tc.Preconditions}</td>
                        <td className="steps-cell">{tc.TestSteps}</td>
                        <td>{tc.TestData}</td>
                        <td>{tc.ExpectedResult}</td>
                        <td>{tc.TestType}</td>
                        <td>{tc.AutomationCandidate}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          ) : (
            <p>No test cases generated. Try uploading a more detailed document.</p>
          )}

          <details>
            <summary>Raw JSON Response</summary>
            <pre>{JSON.stringify(uploadResponse, null, 2)}</pre>
          </details>
        </div>
      )}
    </div>
  )
}

export default App
