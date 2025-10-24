export default function Message({ sender, text }) {
  const isUser = sender === "user";
  return (
    <div
      className={`my-2 flex ${isUser ? "justify-end" : "justify-start"}`}
    >
      <div
        className={`px-4 py-2 rounded-2xl max-w-xs ${
          isUser
            ? "bg-yellow-500 text-white"
            : "bg-gray-300 text-gray-900"
        }`}
      >
        {text}
      </div>
    </div>
  );
}
