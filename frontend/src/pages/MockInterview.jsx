import { useState, useEffect } from "react";
import api from "../api/api";

function MockInterview() {

    const [transcript, setTranscript] = useState("");
    const [question, setQuestion] = useState("Loading...");
    const [interviewId, setInterviewId] = useState(null);
    const [feedback, setFeedback] = useState("");
    const [score, setScore] = useState(0);

    // -----------------------------
    // Text to Speech
    // -----------------------------
    const speak = (text) => {

        window.speechSynthesis.cancel();

        const speech = new SpeechSynthesisUtterance(text);

        speech.lang = "en-US";
        speech.rate = 1;
        speech.pitch = 1;

        window.speechSynthesis.speak(speech);
    };

    // -----------------------------
    // Start Interview Automatically
    // -----------------------------
    useEffect(() => {
        startInterview();
    }, []);

    // -----------------------------
    // Start Interview API
    // -----------------------------
    const startInterview = async () => {

        try {

            const res = await api.post("/mock-interview/start");

            setInterviewId(res.data.interview_id);
            localStorage.setItem(
              "interview_id",
                 res.data.interview_id
                                );
            setQuestion(res.data.question);

            setTimeout(() => {
                speak(res.data.question);
            }, 300);

        } catch (err) {

            console.error(err);

            alert("Unable to start interview.");

        }

    };

    // -----------------------------
    // Submit Answer
    // -----------------------------
    const submitAnswer = async (answer) => {

        try {

            const response = await api.post(
                "/mock-interview/answer",
                {
                    interview_id: interviewId,
                    question: question,
                    answer: answer
                }
            );

            setFeedback(response.data.feedback);
            setScore(response.data.score);
            setQuestion(response.data.next_question);

            setTranscript("");

            setTimeout(() => {
                speak(response.data.next_question);
            }, 500);

        } catch (err) {

            console.error(err);

            alert("Unable to submit answer.");

        }

    };

    // -----------------------------
    // Voice Recognition
    // -----------------------------
    const startListening = () => {

        const SpeechRecognition =
            window.SpeechRecognition ||
            window.webkitSpeechRecognition;

        if (!SpeechRecognition) {
            alert("Speech Recognition is not supported in this browser.");
            return;
        }

        const recognition = new SpeechRecognition();

        recognition.lang = "en-US";
        recognition.interimResults = false;
        recognition.continuous = false;

        recognition.start();

        recognition.onresult = (event) => {

            const text = event.results[0][0].transcript;

            setTranscript(text);

            submitAnswer(text);

        };

        recognition.onerror = (event) => {

            console.log(event);

            if (event.error === "network") {
                alert("Network Error");
            }
            else if (event.error === "not-allowed") {
                alert("Microphone Permission Denied");
            }
            else {
                alert(event.error);
            }

        };

    };

    return (

        <div className="container mt-5">

            <div className="card shadow">

                <div className="card-body text-center">

                    <h2>🎤 AI Voice Interview</h2>

                    <hr />

                    <h4>Question</h4>

                    <div className="alert alert-warning">

                        {question}

                    </div>

                    <button
                        className="btn btn-danger"
                        onClick={startListening}
                    >
                        🎙 Start Speaking
                    </button>

                    <div className="mt-4">

                        <h4>Your Answer</h4>

                        <div className="alert alert-info">

                            {transcript || "Speak something..."}

                        </div>

                    </div>

                    <div className="mt-4">

                        <h4>AI Feedback</h4>

                        <div className="alert alert-success">

                            {feedback || "Feedback will appear here..."}

                        </div>

                    </div>

                    <div className="mt-3">

                        <h4>Score</h4>

                        <div className="alert alert-primary">

                            {score}/10

                        </div>

                    </div>

                </div>

            </div>

        </div>

    );
}

export default MockInterview;