import { Link, useLocation } from "react-router-dom";
import {
  FaHome,
  FaFileAlt,
  FaUserTie,
  FaLaptopCode,
  FaCode,
  FaMicrophone,
  FaChartBar,
  FaSignOutAlt,
} from "react-icons/fa";

function Sidebar() {
  const location = useLocation();

  const menuItems = [
    { name: "Dashboard", icon: <FaHome />, path: "/dashboard" },
    { name: "Resume Analyzer", icon: <FaFileAlt />, path: "/resume" },
    { name: "HR Interview", icon: <FaUserTie />, path: "/hr-interview" },
    { name: "Technical Interview", icon: <FaLaptopCode />, path: "/technical-interview" },
    { name: "Coding Interview", icon: <FaCode />, path: "/coding-interview" },
    { name: "Voice Interview", icon: <FaMicrophone />, path: "/voice-interview" },
    { name: "Performance", icon: <FaChartBar />, path: "/performance" },
  ];

  const logout = () => {
    localStorage.removeItem("token");
    window.location.href = "/";
  };

  return (
    <div
      className="bg-dark text-white p-3"
      style={{
        width: "250px",
        minHeight: "100vh",
        position: "fixed",
        left: 0,
        top: 0,
      }}
    >
      <h3 className="text-center mb-4">🤖 AI Interview</h3>

      {menuItems.map((item) => (
        <Link
          key={item.path}
          to={item.path}
          className={`btn w-100 text-start mb-2 ${
            location.pathname === item.path
              ? "btn-primary"
              : "btn-outline-light"
          }`}
        >
          {item.icon} <span className="ms-2">{item.name}</span>
        </Link>
      ))}

      <button
        className="btn btn-danger w-100 mt-4"
        onClick={logout}
      >
        <FaSignOutAlt /> <span className="ms-2">Logout</span>
      </button>
    </div>
  );
}

export default Sidebar;