import { useState } from "react";
import { sendMessageToBot } from "./services/api";
import InputBox from "./InputBox";
import Message from "./Message";

export default function ChatWindow() {
  const [messages, setMessages] = useState([]);

  const handleSend = async (userMessage) => {
    setMessages([...messages, { sender: "user", text: userMessage }]);
    const reply = await sendMessageToBot(userMessage);
    setMessages((prev) => [...prev, { sender: "bot", text: reply }]);
  };

  return (
    <div className="flex flex-col h-screen bg-gray-100">
        <div className="navbar bg-yellow-600 text-white p-4 text-center font-bold text-xl">
            CHAT WARBLAR
        </div>
      <div className="flex-1 overflow-y-auto p-4">
        {messages.map((m, i) => (
          <Message key={i} sender={m.sender} text={m.text} />
        ))}
      </div>
      <InputBox onSend={handleSend} />
    </div>
  );
}
