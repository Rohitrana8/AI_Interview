import { useState } from "react";
import api from "../api/api";

function TechnicalInterview() {

    const [questions, setQuestions] = useState("");
    const [loading, setLoading] = useState(false);

    const generateQuestions = async () => {

        setLoading(true);
        setQuestions("");

        try {

            const response = await api.get("/technical-interview");

            if (response.data.success) {
                setQuestions(response.data.technical_questions);
            } else {
                alert(response.data.detail || "Unable to generate questions.");
            }

        } catch (error) {

            console.error(error);

            if (error.response) {
                alert(error.response.data.detail);
            } else {
                alert("Server Error");
            }

        } finally {
            setLoading(false);
        }

    };

    return (

        <div className="container mt-5">

            <div className="card shadow">

                <div className="card-body">

                    <h2 className="mb-3">
                        💻 AI Technical Interview
                    </h2>

                    <p className="text-muted">
                        Generate technical interview questions from your uploaded resume.
                    </p>

                    <button
                        className="btn btn-primary"
                        onClick={generateQuestions}
                        disabled={loading}
                    >
                        {loading
                            ? "Generating..."
                            : "Generate Technical Questions"}
                    </button>

                    {loading && (

                        <div className="text-center mt-4">
                            <div className="spinner-border text-primary"></div>
                        </div>

                    )}

                    {questions && (

                        <div className="alert alert-info mt-4">

                            <h5>AI Generated Technical Questions</h5>

                            <pre
                                style={{
                                    whiteSpace: "pre-wrap",
                                    fontFamily: "inherit"
                                }}
                            >
                                {questions}
                            </pre>

                        </div>

                    )}

                </div>

            </div>

        </div>

    );
}

export default TechnicalInterview;