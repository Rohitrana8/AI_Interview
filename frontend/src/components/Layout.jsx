import Sidebar from "./Sidebar";

function Layout({ children }) {
  return (
    <div className="d-flex">
      <Sidebar />

      <div
        style={{
          marginLeft: "250px",
          width: "100%",
          padding: "20px",
        }}
      >
        {children}
      </div>
    </div>
  );
}

export default Layout;