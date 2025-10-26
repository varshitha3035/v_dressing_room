// frontend/src/components/TryOn.jsx
import axios from "axios";
import { useState } from "react";

function TryOn() {
  const [body, setBody] = useState(null);
  const [cloth, setCloth] = useState(null);
  const [result, setResult] = useState(null);
  const [filename, setFilename] = useState(null);

  const handleImage = (e, type) => {
    const reader = new FileReader();
    reader.onload = () => {
      if (type === "body") setBody(reader.result);
      else setCloth(reader.result);
    };
    reader.readAsDataURL(e.target.files[0]);
  };

  const handleTryon = async () => {
    try {
      const res = await axios.post("http://localhost:5000/tryon", {
        body,
        cloth,
      });
      setResult("data:image/png;base64," + res.data.result);
      setFilename(res.data.filename);
    } catch (err) {
      console.error("AxiosError", err);
      alert("Try-on failed!");
    }
  };

  const addToWardrobe = async () => {
    if (!filename) return alert("Try on an outfit first!");
    try {
      await axios.post("http://localhost:5000/wardrobe", { filename });
      alert("Outfit added to wardrobe!");
    } catch (err) {
      console.error(err);
      alert("Failed to add to wardrobe.");
    }
  };

  return (
    <div className="tryon-container">
      <h2>AI Virtual Try-On</h2>
      <input type="file" onChange={(e) => handleImage(e, "body")} />
      <input type="file" onChange={(e) => handleImage(e, "cloth")} />
      <button onClick={handleTryon}>Try On</button>

      {result && (
        <div style={{ marginTop: "20px" }}>
          <img src={result} alt="Try-on result" width="300" />
          <br />
          <button onClick={addToWardrobe}>Add to Wardrobe</button>
        </div>
      )}
    </div>
  );
}

export default TryOn;
