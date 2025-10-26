import React, { useState } from 'react';
import axios from 'axios';

function Recommender() {
  const [query, setQuery] = useState('');
  const [response, setResponse] = useState('');

  const handleAsk = async () => {
    if (!query.trim()) {
      alert("Please enter a question");
      return;
    }

    try {
      const res = await axios.post('http://localhost:5000/recommend', { query });
      if (res.data.status === 'ok') {
        setResponse(res.data.response);
      } else {
        setResponse('Error: ' + res.data.message);
      }
    } catch (err) {
      console.error(err);
      setResponse('Server error. Please check if backend is running.');
    }
  };

  return (
    <div className="flex flex-col items-center p-6">
      <h2 className="text-xl font-semibold mb-3">AI Fashion Recommender 👗</h2>

      <textarea
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        placeholder="Ask about outfit ideas (e.g., What should I wear for a winter party?)"
        className="border rounded p-2 w-96 h-24"
      />

      <button
        onClick={handleAsk}
        className="mt-3 bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
      >
        Ask
      </button>

      {response && (
        <div className="mt-4 bg-gray-100 p-3 rounded shadow w-96 text-center">
          <p>{response}</p>
        </div>
      )}
    </div>
  );
}

export default Recommender;
