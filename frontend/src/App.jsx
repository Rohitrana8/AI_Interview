import { BrowserRouter, Routes, Route } from "react-router-dom";

import Layout from "./components/Layout";

import Login from "./pages/Login";
import Register from "./pages/Register";
import Dashboard from "./pages/Dashboard";
import Resume from "./pages/Resume";
import HRInterview from "./pages/HRInterview";
import TechnicalInterview from "./pages/TechnicalInterview";
import CodingInterview from "./pages/CodingInterview";
import MockInterview from "./pages/MockInterview";
import Performance from "./pages/Performance";

function App() {
  return (
    <BrowserRouter>
      <Routes>

        {/* Public Routes */}
        <Route path="/" element={<Login />} />
        <Route path="/register" element={<Register />} />

        {/* Dashboard */}
        <Route
          path="/dashboard"
          element={
            <Layout>
              <Dashboard />
            </Layout>
          }
        />

        {/* Resume */}
        <Route
          path="/resume"
          element={
            <Layout>
              <Resume />
            </Layout>
          }
        />

        {/* HR Interview */}
        <Route
          path="/hr-interview"
          element={
            <Layout>
              <HRInterview />
            </Layout>
          }
        />

        {/* Technical Interview */}
        <Route
          path="/technical-interview"
          element={
            <Layout>
              <TechnicalInterview />
            </Layout>
          }
        />

        {/* Coding Interview */}
        <Route
          path="/coding-interview"
          element={
            <Layout>
              <CodingInterview />
            </Layout>
          }
        />

        {/* AI Voice Interview */}
        <Route
          path="/voice-interview"
          element={
            <Layout>
              <MockInterview />
            </Layout>
          }
        />

        {/* Performance */}
        <Route
          path="/performance"
          element={
            <Layout>
              <Performance />
            </Layout>
          }
        />

      </Routes>
    </BrowserRouter>
  );
}

export default App;