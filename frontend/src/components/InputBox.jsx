import { useState } from "react";

export default function InputBox({ onSend }) {
  const [message, setMessage] = useState("");

  const handleSend = () => {
    if (!message.trim()) return;
    onSend(message);
    setMessage("");
  };

  return (
    <div className="flex p-3 bg-white border-t">
      <input
        className="flex-1 border rounded-lg p-2 mr-2"
        value={message}
        onChange={(e) => setMessage(e.target.value)}
        placeholder="Ketik pesan..."
      />
      <button
        onClick={handleSend}
        className="bg-yellow-500 text-white rounded-lg px-4 py-2 hover:bg-blue-600"
      >
        Kirim
      </button>
    </div>
  );
}
