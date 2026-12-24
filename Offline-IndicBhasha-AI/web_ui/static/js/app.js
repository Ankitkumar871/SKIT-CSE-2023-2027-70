
const messageInput = document.getElementById("messageInput");
const sendButton = document.getElementById("sendButton");
const messages = document.getElementById("messages");
const welcomeScreen = document.getElementById("welcomeScreen");

/* =========================================
   Voice Output - Browser Speech Synthesis
   ========================================= */

let currentSpeechLanguage = "en";

function normalizeLanguage(language) {
    const value = String(language || "").toLowerCase();

    if (value === "hi" || value.includes("hindi")) {
        return "hi-IN";
    }

    if (value === "en" || value.includes("english")) {
        return "en-US";
    }

    const selected = document.getElementById("voiceLanguage")?.value;
    return selected === "hi" ? "hi-IN" : "en-US";
}

function stopSpeaking() {
    if ("speechSynthesis" in window) {
        window.speechSynthesis.cancel();
    }
}

function speakText(text, language = "en") {
    if (!("speechSynthesis" in window)) {
        updateVoiceStatus("Speech output is not supported.");
        return;
    }

    if (!text || !text.trim()) return;

    stopSpeaking();

    const utterance = new SpeechSynthesisUtterance(text);
    const lang = normalizeLanguage(language);

    utterance.lang = lang;
    utterance.rate = 0.95;
    utterance.pitch = 1;
    utterance.volume = 1;

    const voices = window.speechSynthesis.getVoices();

    const matchingVoice = voices.find(voice =>
        voice.lang.toLowerCase() === lang.toLowerCase()
    ) || voices.find(voice =>
        voice.lang.toLowerCase().startsWith(lang.slice(0, 2).toLowerCase())
    );

    if (matchingVoice) {
        utterance.voice = matchingVoice;
    }

    utterance.onstart = () => {
        updateVoiceStatus("AI is speaking...");
    };

    utterance.onend = () => {
        updateVoiceStatus("Voice ready");
    };

    utterance.onerror = (event) => {
        console.error("Speech error:", event.error);
        updateVoiceStatus("Speech playback failed.");
    };

    currentSpeechLanguage = lang;
    window.speechSynthesis.speak(utterance);
}

function updateVoiceStatus(message) {
    const status = document.getElementById("voiceStatus");

    if (status) {
        status.textContent = message;
    }
}

/* =========================================
   Add Chat Message
   ========================================= */

function addMessage(text, sender, language = "en") {
    const message = document.createElement("div");
    message.className = `message ${sender}`;

    if (sender === "assistant") {
        const avatar = document.createElement("div");
        avatar.className = "message-avatar";
        avatar.textContent = "✦";
        message.appendChild(avatar);
    }

    const content = document.createElement("div");
    content.className = "message-content";

    const bubble = document.createElement("div");
    bubble.className = "message-bubble";
    bubble.textContent = text;

    content.appendChild(bubble);

    if (sender === "assistant") {
        const speakerButton = document.createElement("button");

        speakerButton.type = "button";
        speakerButton.className = "speaker-btn";
        speakerButton.textContent = "🔊";
        speakerButton.title = "Listen to this answer";

        speakerButton.addEventListener("click", () => {
            speakText(text, language);
        });

        content.appendChild(speakerButton);
    }

    message.appendChild(content);
    messages.appendChild(message);

    const chatArea = document.getElementById("chatArea");
    chatArea.scrollTop = chatArea.scrollHeight;
}

/* =========================================
   Typing Indicator
   ========================================= */

function showTyping() {
    const typing = document.createElement("div");

    typing.className = "typing-indicator";
    typing.id = "typingIndicator";

    typing.innerHTML = `
        <span></span>
        <span></span>
        <span></span>
    `;

    messages.appendChild(typing);

    const chatArea = document.getElementById("chatArea");
    chatArea.scrollTop = chatArea.scrollHeight;
}

function removeTyping() {
    const typing = document.getElementById("typingIndicator");

    if (typing) {
        typing.remove();
    }
}

/* =========================================
   Send Chat Message
   ========================================= */

async function sendMessage() {
    const question = messageInput.value.trim();

    if (!question || sendButton.disabled) return;

    stopSpeaking();

    welcomeScreen.style.display = "none";

    addMessage(question, "user");

    messageInput.value = "";
    messageInput.style.height = "auto";

    sendButton.disabled = true;

    showTyping();

    try {
        const response = await fetch("/api/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: question
            })
        });

        const data = await response.json();

        removeTyping();

        if (!response.ok) {
            throw new Error(data.error || "Something went wrong.");
        }

        const answer = data.answer || "No answer received.";

        const answerLanguage = normalizeLanguage(
            data.language || document.getElementById("voiceLanguage")?.value
        );

        addMessage(answer, "assistant", answerLanguage);

        const speakCheckbox = document.getElementById("speakAnswers");

        if (speakCheckbox && speakCheckbox.checked) {
            speakText(answer, answerLanguage);
        }

    } catch (error) {
        removeTyping();

        addMessage(
            "Sorry, I couldn't process your request. " + error.message,
            "assistant"
        );

    } finally {
        sendButton.disabled = false;
        messageInput.focus();
    }
}

/* =========================================
   Suggestion Cards
   ========================================= */

function useSuggestion(question) {
    messageInput.value = question;
    sendMessage();
}

/* =========================================
   New Chat
   ========================================= */

function newChat() {
    stopSpeaking();

    messages.innerHTML = "";
    welcomeScreen.style.display = "flex";

    messageInput.value = "";
    messageInput.style.height = "auto";

    updateVoiceStatus("Voice ready");
    messageInput.focus();
}

/* =========================================
   Sidebar
   ========================================= */

function toggleSidebar() {
    document.querySelector(".sidebar").classList.toggle("open");
}

/* =========================================
   Offline Voice Input - Vosk
   ========================================= */

async function startVoiceInput() {
    const micButton = document.getElementById("micButton");
    const voiceStatus = document.getElementById("voiceStatus");
    const voiceLanguage = document.getElementById("voiceLanguage");

    if (!micButton || !voiceStatus || !voiceLanguage) {
        console.error("Voice controls not found.");
        return;
    }

    const language = voiceLanguage.value;

    stopSpeaking();

    micButton.disabled = true;
    micButton.classList.add("recording");

    voiceStatus.textContent = "Listening... Speak now";

    try {
        const response = await fetch("/api/voice-input", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                language: language
            })
        });

        const data = await response.json();

        if (!response.ok || !data.success) {
            throw new Error(data.error || "Voice recognition failed.");
        }

        if (data.text && data.text.trim()) {
            messageInput.value = data.text.trim();

            messageInput.style.height = "auto";
            messageInput.style.height =
                Math.min(messageInput.scrollHeight, 130) + "px";

            messageInput.focus();

            voiceStatus.textContent = "Voice captured successfully";
        } else {
            voiceStatus.textContent = "No speech detected. Try again.";
        }

    } catch (error) {
        console.error("Voice input error:", error);
        voiceStatus.textContent = error.message || "Voice input failed.";

    } finally {
        micButton.disabled = false;
        micButton.classList.remove("recording");
    }
}

/* =========================================
   Keyboard Events
   ========================================= */

messageInput.addEventListener("keydown", function(event) {
    if (event.key === "Enter" && !event.shiftKey) {
        event.preventDefault();
        sendMessage();
    }
});

/* =========================================
   Auto Resize Textarea
   ========================================= */

messageInput.addEventListener("input", function() {
    this.style.height = "auto";
    this.style.height = Math.min(this.scrollHeight, 130) + "px";
});

/* =========================================
   Load Browser Voices
   ========================================= */

if ("speechSynthesis" in window) {
    window.speechSynthesis.getVoices();

    window.speechSynthesis.onvoiceschanged = () => {
        console.log(
            "Available speech voices:",
            window.speechSynthesis.getVoices().map(v => v.lang)
        );
    };
}
