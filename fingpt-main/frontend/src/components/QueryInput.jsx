import React, { useState } from "react";

const QueryInput = ({ onSend }) => {
  const [input, setInput] = useState("");

  const handleSend = () => {
    if (input.trim()) {
      onSend(input);
      setInput("");
    }
  };

  return (
    <div className="flex mt-4">
      <input
        className="flex-1 border border-gray-400 rounded-l-lg p-3"
        placeholder="Ask FinGPT anything about finance..."
        value={input}
        onChange={(e) => setInput(e.target.value)}
        onKeyDown={(e) => e.key === "Enter" && handleSend()}
      />
      <button
        onClick={handleSend}
        className="bg-blue-600 text-white px-5 py-3 rounded-r-lg hover:bg-blue-700"
      >
        Send
      </button>
    </div>
  );
};

export default QueryInput;