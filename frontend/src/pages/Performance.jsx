import api from "../api/api";

function Performance() {

    const downloadReport = async () => {

        try {

            const interviewId = localStorage.getItem("interview_id");

            if (!interviewId) {
                alert("No interview found.");
                return;
            }

            const response = await api.get(
                `/report/${interviewId}`,
                {
                    responseType: "blob",
                }
            );

            const url = window.URL.createObjectURL(
                new Blob([response.data])
            );

            const link = document.createElement("a");

            link.href = url;

            link.setAttribute(
                "download",
                `Interview_Report_${interviewId}.pdf`
            );

            document.body.appendChild(link);

            link.click();

            link.remove();

        } catch (err) {

            console.log(err);

            alert("Unable to download report.");

        }

    };

    return (

        <div className="container mt-5">

            <div className="card shadow">

                <div className="card-body text-center">

                    <h2>📊 Interview Performance</h2>

                    <hr />

                    <p>
                        Download your complete AI Interview Report.
                    </p>

                    <button
                        className="btn btn-success btn-lg"
                        onClick={downloadReport}
                    >
                        📄 Download PDF Report
                    </button>

                </div>

            </div>

        </div>

    );
}

export default Performance;