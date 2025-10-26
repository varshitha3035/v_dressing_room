// frontend/src/App.jsx
import { useState } from "react";
import TryOn from "./components/TryOn";
import Wardrobe from "./components/Wardrobe";
import Recommender from "./components/Recommender";

function App() {
  const [page, setPage] = useState("tryon");

  return (
    <div style={{ textAlign: "center", padding: "20px" }}>
      <h1>AI Virtual Dressing Room 👗</h1>

      <div style={{ marginBottom: "20px" }}>
        <button
          onClick={() => setPage("tryon")}
          style={{
            marginRight: "10px",
            padding: "8px 16px",
            backgroundColor: page === "tryon" ? "#007bff" : "#ccc",
            color: "white",
            border: "none",
            borderRadius: "8px",
            cursor: "pointer",
          }}
        >
          Try On
        </button>

        <button
          onClick={() => setPage("wardrobe")}
          style={{
            marginRight: "10px",
            padding: "8px 16px",
            backgroundColor: page === "wardrobe" ? "#007bff" : "#ccc",
            color: "white",
            border: "none",
            borderRadius: "8px",
            cursor: "pointer",
          }}
        >
          Wardrobe
        </button>

        <button
          onClick={() => setPage("recommender")}
          style={{
            padding: "8px 16px",
            backgroundColor: page === "recommender" ? "#007bff" : "#ccc",
            color: "white",
            border: "none",
            borderRadius: "8px",
            cursor: "pointer",
          }}
        >
          Recommender
        </button>
      </div>

      {/* Page Routing */}
      {page === "tryon" && <TryOn />}
      {page === "wardrobe" && <Wardrobe />}
      {page === "recommender" && <Recommender />}
    </div>
  );
}

export default App;


