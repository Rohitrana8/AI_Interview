import { useState } from "react";
import api from "../api/api";

function Resume() {

    const [file, setFile] = useState(null);
    const [analysis, setAnalysis] = useState("");

    const uploadResume = async () => {

        if (!file) {
            alert("Please select a resume.");
            return;
        }

        const formData = new FormData();
        formData.append("file", file);

        try {

            const response = await api.post(
                "/upload-resume",
                formData,
                {
                    headers: {
                        "Content-Type": "multipart/form-data",
                    },
                }
            );

            alert(response.data.message);

        } catch (error) {
            console.log(error);
            alert("Resume upload failed.");
        }

    };

    const analyzeResume = async () => {

        try {

            const response = await api.get("/analyze-resume");

            setAnalysis(response.data.analysis);

        } catch (error) {

            console.log(error);

            alert("Analysis failed.");

        }

    };

    return (

        <div className="container mt-5">

            <div className="card shadow">

                <div className="card-body">

                    <h2>📄 Resume Analyzer</h2>

                    <input
                        type="file"
                        className="form-control mt-3"
                        accept=".pdf,.doc,.docx"
                        onChange={(e) => setFile(e.target.files[0])}
                    />

                    <button
                        className="btn btn-primary mt-3"
                        onClick={uploadResume}
                    >
                        Upload Resume
                    </button>

                    <button
                        className="btn btn-success mt-3 ms-3"
                        onClick={analyzeResume}
                    >
                        Analyze Resume
                    </button>

                    {analysis && (

                        <div className="mt-4">

                            <h4>AI Analysis</h4>

                            <pre
                                style={{
                                    whiteSpace: "pre-wrap",
                                    background: "#f8f9fa",
                                    padding: "15px",
                                    borderRadius: "10px"
                                }}
                            >
                                {analysis}
                            </pre>

                        </div>

                    )}

                </div>

            </div>

        </div>

    );

}

export default Resume;