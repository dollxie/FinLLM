import React from "react";

const MessageBubble = ({ sender, text, agent }) => {
  const isUser = sender === "user";
  return (
    <div
      className={`flex ${isUser ? "justify-end" : "justify-start"} mb-2`}
    >
      <div
        className={`max-w-[70%] p-3 rounded-2xl ${
          isUser ? "bg-blue-600 text-white" : "bg-gray-200 text-black"
        }`}
      >
        {!isUser && agent && (
          <div className="text-xs text-gray-500 mb-1">
            Agent: {agent}
          </div>
        )}
        <div>{text}</div>
      </div>
    </div>
  );
};

export default MessageBubble;
