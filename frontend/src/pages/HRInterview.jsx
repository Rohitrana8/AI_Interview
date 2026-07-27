import { useEffect, useState } from "react";
import api from "../api/api";

function HRInterview() {
  const [questions, setQuestions] = useState("");
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadQuestions();
  }, []);

  const loadQuestions = async () => {
    try {
      const res = await api.get("/hr-interview");

      setQuestions(res.data.hr_questions);
    } catch (err) {
      console.error(err);

      alert("Unable to load HR Interview Questions");
    }

    setLoading(false);
  };

  return (
    <div className="container mt-5">

      <div className="card shadow">

        <div className="card-body">

          <h2 className="mb-4">
            👨‍💼 AI HR Interview
          </h2>

          {loading ? (

            <div className="text-center">

              <div className="spinner-border"></div>

            </div>

          ) : (

            <pre
              style={{
                whiteSpace: "pre-wrap",
                fontSize: "16px"
              }}
            >
              {questions}
            </pre>

          )}

        </div>

      </div>

    </div>
  );
}

export default HRInterview;