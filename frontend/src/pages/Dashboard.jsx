import { useEffect, useState } from "react";
import api from "../api/api";

function Dashboard() {

    const [data, setData] = useState({
        total_interviews: 0,
        completed_interviews: 0,
        average_score: 0,
        highest_score: 0
    });

    useEffect(() => {
        loadDashboard();
    }, []);

    const loadDashboard = async () => {

        try {

            const res = await api.get("/dashboard");

            setData(res.data);

        } catch (err) {

            console.log(err);

        }

    };

    const progress =
        data.total_interviews === 0
            ? 0
            : Math.round(
                  (data.completed_interviews /
                      data.total_interviews) *
                      100
              );

    return (

        <div className="container-fluid p-4">

            <h1 className="text-center mb-5">
                🚀 AI Interview Dashboard
            </h1>

            <div className="row">

                <div className="col-md-3 mb-4">
                    <div className="card shadow border-0 text-center">
                        <div className="card-body">
                            <h5>Total Interviews</h5>
                            <h1>{data.total_interviews}</h1>
                        </div>
                    </div>
                </div>

                <div className="col-md-3 mb-4">
                    <div className="card shadow border-0 text-center">
                        <div className="card-body">
                            <h5>Completed</h5>
                            <h1>{data.completed_interviews}</h1>
                        </div>
                    </div>
                </div>

                <div className="col-md-3 mb-4">
                    <div className="card shadow border-0 text-center">
                        <div className="card-body">
                            <h5>Average Score</h5>
                            <h1>{data.average_score}</h1>
                        </div>
                    </div>
                </div>

                <div className="col-md-3 mb-4">
                    <div className="card shadow border-0 text-center">
                        <div className="card-body">
                            <h5>Highest Score</h5>
                            <h1>{data.highest_score}</h1>
                        </div>
                    </div>
                </div>

            </div>

            <div className="card shadow border-0 mt-4">

                <div className="card-body">

                    <h4>Interview Progress</h4>

                    <div className="progress mt-3" style={{height:"30px"}}>

                        <div
                            className="progress-bar progress-bar-striped progress-bar-animated"
                            style={{width:`${progress}%`}}
                        >

                            {progress}%

                        </div>

                    </div>

                </div>

            </div>

        </div>

    );
}

export default Dashboard;