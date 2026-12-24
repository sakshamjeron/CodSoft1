
async function clearChat() {

    const chatBox = document.getElementById("chat-box");

    try {
        await fetch("/clear", {
            method: "POST"
        });

        chatBox.innerHTML = `
            <div class="bot-message">
                HEHE! Welcome back! I'm Anya! 💗
            </div>
        `;

        document.getElementById("mood-emoji").textContent = "😆";

        document.getElementById("mood-text").textContent =
            "Anya is excited to meet you!";

    } catch (error) {
        console.error("Could not reset Anya's memory:", error);
    }
}

async function sendMessage() {

    const input = document.getElementById("user-input");
    const chatBox = document.getElementById("chat-box");

    const userMessage = input.value.trim();

    // Ignore empty messages
    if (userMessage === "") {
        return;
    }

    // Display user's message
    const userBubble = document.createElement("div");
    userBubble.className = "user-message";
    userBubble.textContent = userMessage;

    chatBox.appendChild(userBubble);

    // Clear input
    input.value = "";

    // Scroll to latest message
    chatBox.scrollTop = chatBox.scrollHeight;

    // Create Anya's typing animation
    const typingBubble = document.createElement("div");
    typingBubble.className = "typing-bubble";

    typingBubble.innerHTML = `
        <span class="typing-dot"></span>
        <span class="typing-dot"></span>
        <span class="typing-dot"></span>
    `;

    chatBox.appendChild(typingBubble);

    chatBox.scrollTop = chatBox.scrollHeight;

    try {

        // Send message to Flask
        const response = await fetch("/chat", {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                message: userMessage
            })
        });

        if (!response.ok) {
            throw new Error("Server error");
        }
const data = await response.json();
// Update Anya's mood based on her reply
const moodEmoji = document.getElementById("mood-emoji");
const moodText = document.getElementById("mood-text");

const message = userMessage.toLowerCase();

if (message.includes("peanut") || message.includes("peanuts")) {
    moodEmoji.textContent = "🥜";
    moodText.textContent = "PEANUTS! Anya is super excited!";
}
else if (message.includes("sad") || message.includes("unhappy")) {
    moodEmoji.textContent = "🥺";
    moodText.textContent = "Anya wants to cheer you up!";
}
else if (message.includes("happy")) {
    moodEmoji.textContent = "😆";
    moodText.textContent = "Waku waku! Anya is happy!";
}
else if (message.includes("cute") || message.includes("beautiful")) {
    moodEmoji.textContent = "😳";
    moodText.textContent = "Heh?! Anya is blushing!";
}
else if (message.includes("joke") || message.includes("funny")) {
    moodEmoji.textContent = "😂";
    moodText.textContent = "Anya is ready to laugh!";
}
else {
    moodEmoji.textContent = "🤔";
    moodText.textContent = "Anya is thinking...";
}
// Let Anya think for a little while
await new Promise(resolve => setTimeout(resolve, 800));

// Remove typing animation
typingBubble.remove();
        // Display Anya's reply
        const botBubble = document.createElement("div");
        botBubble.className = "bot-message";
        botBubble.textContent = data.reply;

        chatBox.appendChild(botBubble);

        chatBox.scrollTop = chatBox.scrollHeight;

    } catch (error) {

        console.error("Chat error:", error);

        typingBubble.remove();

        const errorBubble = document.createElement("div");
        errorBubble.className = "bot-message";
        errorBubble.textContent =
            "Oops! Anya couldn't connect. Try again! 💗";

        chatBox.appendChild(errorBubble);

        chatBox.scrollTop = chatBox.scrollHeight;
    }
}


// Send message when Enter is pressed
document.getElementById("user-input").addEventListener("keydown", function(event) {

    if (event.key === "Enter") {
        sendMessage();
    }

});
