import { Link } from "react-router-dom";

function Landing() {
  return (
    <div style={{ textAlign: "center", marginTop: "100px" }}>
      <h1>🎓 Smart Career Advisor</h1>
      <p>Find the best career using ML</p>

      <Link to="/login">
        <button>Login</button>
      </Link>

      <Link to="/register" style={{ marginLeft: "10px" }}>
        <button>Register</button>
      </Link>
    </div>
  );
}

export default Landing;
