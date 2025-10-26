// frontend/src/components/Wardrobe.jsx
import axios from "axios";
import { useEffect, useState } from "react";

function Wardrobe() {
  const [items, setItems] = useState([]);

  const loadWardrobe = async () => {
    const res = await axios.get("http://localhost:5000/wardrobe");
    setItems(res.data.wardrobe);
  };

  const deleteItem = async (filename) => {
    await axios.delete(`http://localhost:5000/wardrobe/${filename}`);
    loadWardrobe();
  };

  useEffect(() => {
    loadWardrobe();
  }, []);

  return (
    <div>
      <h2>Your Wardrobe</h2>
      <div style={{ display: "flex", flexWrap: "wrap", gap: "15px" }}>
        {items.length === 0 && <p>No outfits saved yet.</p>}
        {items.map((file, index) => (
          <div key={index} style={{ textAlign: "center" }}>
            <img
              src={`http://localhost:5000/static/results/${file}`}
              alt="outfit"
              width="200"
            />
            <br />
            <button onClick={() => deleteItem(file)}>Delete</button>
          </div>
        ))}
      </div>
    </div>
  );
}

export default Wardrobe;
