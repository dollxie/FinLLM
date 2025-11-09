import React, { useState } from "react";
import MessageBubble from "./MessageBubble";
import QueryInput from "./QueryInput";
import { sendQuery } from "../hooks/useApi";

const ChatWindow = () => {
  const [messages, setMessages] = useState([]);

  const handleSend = async (text) => {
    const userMessage = { sender: "user", text };
    setMessages((prev) => [...prev, userMessage]);

    const response = await sendQuery(text);
    const aiMessage = {
      sender: "fingpt",
      text: response.response || response.error || "No response",
      agent: response.selected_agent || "Unknown",
    };

    setMessages((prev) => [...prev, aiMessage]);
  };

  return (
    <div className="max-w-3xl mx-auto bg-white shadow-lg rounded-2xl p-6 mt-10 border border-gray-300">
      <h2 className="text-xl font-semibold mb-4 text-center">💬 FinGPT Assistant</h2>
      <div className="h-[60vh] overflow-y-auto border border-gray-200 rounded-lg p-3 bg-gray-50 mb-3">
        {messages.map((msg, index) => (
          <MessageBubble key={index} sender={msg.sender} text={msg.text} agent={msg.agent} />
        ))}
      </div>
      <QueryInput onSend={handleSend} />
    </div>
  );
};

export default ChatWindow;