// Single chat session
let currentChat = [];

/* ---------------- SEND MESSAGE ---------------- */
async function sendMessage() {
    const input = document.getElementById("user-input");
    const message = input.value.trim();
    if (!message) return;

    removeWelcome();
    addMessage("user", message);
    input.value = "";

    try {
        const res = await fetch("http://localhost:8000/chat", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message })
        });
        const data = await res.json();
        addMessage("bot", data.reply);
    } catch {
        addMessage(
            "bot",
            "I can help with greetings, chatbot info, and basic questions. Try asking that 😊"
        );
    }
}

/* ---------------- ADD MESSAGE WITH ICON ---------------- */
function addMessage(type, text) {
    const chatBox = document.getElementById("chat-box");

    const row = document.createElement("div");
    row.className = `message-row ${type}`;

    const avatar = document.createElement("img");
    avatar.className = "avatar";
    avatar.src = type === "user" ? "user.png" : "bot.png";

    const bubble = document.createElement("div");
    bubble.className = "message";
    bubble.textContent = text;

    if (type === "user") {
        row.appendChild(bubble);
        row.appendChild(avatar);
    } else {
        row.appendChild(avatar);
        row.appendChild(bubble);
    }

    chatBox.appendChild(row);
    chatBox.scrollTop = chatBox.scrollHeight;

    currentChat.push({ type, text });
}

/* ---------------- START NEW CHAT ---------------- */
function startNewChat() {
    currentChat = [];
    document.getElementById("chat-box").innerHTML =
        `<div class="welcome">Ready when you are.</div>`;
}

/* ---------------- HELPERS ---------------- */
function removeWelcome() {
    const welcome = document.querySelector(".welcome");
    if (welcome) welcome.remove();
}

/* ---------------- ENTER KEY SUPPORT ---------------- */
document.getElementById("user-input").addEventListener("keydown", e => {
    if (e.key === "Enter") sendMessage();
});
