import { useState } from "react";
import api from "../api/api";

function CodingInterview() {

    const [question, setQuestion] = useState("");
    const [code, setCode] = useState("");
    const [feedback, setFeedback] = useState("");
    const [output, setOutput] = useState("");
    const [error, setError] = useState("");
    const [loading, setLoading] = useState(false);

    // -----------------------------
    // Generate Coding Question
    // -----------------------------
    const generateQuestion = async () => {

        setLoading(true);

        setQuestion("");
        setCode("");
        setFeedback("");
        setOutput("");
        setError("");

        try {

            const response = await api.get("/coding-interview");

            if (response.data.coding_questions) {
                setQuestion(response.data.coding_questions);
            } else {
                alert("No coding question received.");
            }

        } catch (err) {

            console.error(err);

            if (err.response) {
                alert(err.response.data.detail);
            } else {
                alert("Unable to generate coding question.");
            }

        } finally {

            setLoading(false);

        }

    };

    // -----------------------------
    // Run Code
    // -----------------------------
    const runCode = async () => {

        if (!code.trim()) {
            alert("Please write some code first.");
            return;
        }

        setLoading(true);

        setOutput("");
        setError("");

        try {

            const response = await api.post("/run-code", {
                code: code
            });

            setOutput(response.data.output);
            setError(response.data.error);

        } catch (err) {

            console.error(err);

            alert("Unable to run code.");

        } finally {

            setLoading(false);

        }

    };

    // -----------------------------
    // Submit Code
    // -----------------------------
    const submitCode = async () => {

        if (!code.trim()) {
            alert("Please write some code first.");
            return;
        }

        setLoading(true);

        try {

            const response = await api.post(
                "/coding-interview/evaluate",
                {
                    question: question,
                    code: code
                }
            );

            setFeedback(response.data.feedback);

        } catch (err) {

            console.error(err);

            if (err.response) {
                alert(err.response.data.detail);
            } else {
                alert("Unable to evaluate code.");
            }

        } finally {

            setLoading(false);

        }

    };

    return (

        <div className="container mt-5">

            <div className="card shadow">

                <div className="card-body">

                    <h2>💻 AI Coding Interview</h2>

                    <p className="text-muted">
                        Generate coding interview questions based on your resume.
                    </p>

                    <button
                        className="btn btn-success mb-4"
                        onClick={generateQuestion}
                        disabled={loading}
                    >
                        {loading
                            ? "Generating..."
                            : "Generate Coding Question"}
                    </button>

                    {loading && (
                        <div className="text-center mb-4">
                            <div className="spinner-border text-success"></div>
                        </div>
                    )}

                    {question && (
                        <>

                            <div className="alert alert-warning">

                                <h5>Coding Question</h5>

                                <pre
                                    style={{
                                        whiteSpace: "pre-wrap",
                                        fontFamily: "inherit"
                                    }}
                                >
                                    {question}
                                </pre>

                            </div>

                            <label className="form-label">
                                Your Python Solution
                            </label>

                            <textarea
                                className="form-control"
                                rows="15"
                                placeholder="Write your Python code here..."
                                value={code}
                                onChange={(e) => setCode(e.target.value)}
                            />

                            <div className="mt-3">

                                <button
                                    className="btn btn-success me-2"
                                    onClick={runCode}
                                    disabled={loading}
                                >
                                    ▶ Run Code
                                </button>

                                <button
                                    className="btn btn-primary"
                                    onClick={submitCode}
                                    disabled={loading}
                                >
                                    {loading
                                        ? "Evaluating..."
                                        : "Submit Code"}
                                </button>

                            </div>

                        </>
                    )}

                    {output && (

                        <div className="alert alert-success mt-4">

                            <h5>Program Output</h5>

                            <pre>{output}</pre>

                        </div>

                    )}

                    {error && (

                        <div className="alert alert-danger mt-4">

                            <h5>Runtime Error</h5>

                            <pre>{error}</pre>

                        </div>

                    )}

                    {feedback && (

                        <div className="alert alert-info mt-4">

                            <h5>AI Feedback</h5>

                            <pre
                                style={{
                                    whiteSpace: "pre-wrap",
                                    fontFamily: "inherit"
                                }}
                            >
                                {feedback}
                            </pre>

                        </div>

                    )}

                </div>

            </div>

        </div>

    );
}

export default CodingInterview;