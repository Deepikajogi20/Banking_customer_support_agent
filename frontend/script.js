const API_URL = "https://smartbank-ai-fd81.onrender.com";

const $ = (id) => document.getElementById(id);

let currentRole = "customer";
let currentLanguage = localStorage.getItem("smartbank_language") || "English";
let chatHistory = [];
let chatCount = 0;
let waiting = false;

let conversationChart = null;
let complaintChart = null;

const sampleTransactions = [
  {
    name: "Grocery purchase",
    date: "Demo record",
    category: "Shopping",
    amount: "- ₹1,250",
  },
  {
    name: "Sample salary credit",
    date: "Demo record",
    category: "Income",
    amount: "+ ₹35,000",
  },
  {
    name: "Utility bill",
    date: "Demo record",
    category: "Bills",
    amount: "- ₹1,800",
  },
  {
    name: "Online purchase",
    date: "Demo record",
    category: "Shopping",
    amount: "- ₹2,400",
  },
];

// =====================================
// COMPLAINT STORAGE
// =====================================

function getComplaints() {
  try {
    return JSON.parse(
      localStorage.getItem("smartbank_demo_complaints") || "[]",
    );
  } catch {
    return [];
  }
}

function saveComplaints(data) {
  localStorage.setItem("smartbank_demo_complaints", JSON.stringify(data));
}

// =====================================
// DASHBOARD NAVIGATION
// =====================================

function showPage(pageId) {
  document.querySelectorAll(".page-section").forEach((page) => {
    page.classList.remove("active");
  });

  const target = $(pageId);

  if (!target) return;

  target.classList.add("active");

  document.querySelectorAll(".nav-item").forEach((button) => {
    button.classList.toggle("active", button.dataset.view === pageId);
  });

  const activeButton = document.querySelector(
    `.nav-item[data-view="${pageId}"]`,
  );

  $("pageTitle").textContent = activeButton?.textContent.trim() || "Overview";

  $("pageSubtitle").textContent = "SmartBank AI Banking Support Platform";

  $("sidebar").classList.remove("open");

  if (pageId === "analytics") {
    setTimeout(renderCharts, 100);
  }

  if (pageId === "complaints") {
    renderComplaints();
  }
}

document.querySelectorAll(".nav-item").forEach((button) => {
  button.addEventListener("click", () => {
    const page = button.dataset.view;

    if (currentRole === "customer" && ["analytics"].includes(page)) {
      return;
    }

    if (
      currentRole === "admin" &&
      ["accounts", "cards", "transactions"].includes(page)
    ) {
      return;
    }

    showPage(page);
  });
});

document.querySelectorAll("[data-go]").forEach((button) => {
  button.addEventListener("click", () => {
    showPage(button.dataset.go);
  });
});

$("menuToggle").addEventListener("click", () => {
  $("sidebar").classList.toggle("open");
});

// =====================================
// CUSTOMER / ADMIN MODE
// =====================================

function switchRole(role) {
  currentRole = role;

  const admin = role === "admin";

  document.querySelectorAll(".customer-only").forEach((element) => {
    element.classList.toggle("hidden", admin);
  });

  document.querySelectorAll(".admin-only").forEach((element) => {
    element.classList.toggle("hidden", !admin);
  });

  $("profileName").textContent = admin ? "Demo Administrator" : "Demo Customer";

  $("profileRole").textContent = admin ? "Administrator" : "Customer";

  $("profileAvatar").textContent = admin ? "A" : "C";

  $("welcomeTitle").textContent = admin
    ? "Welcome, Administrator"
    : "Welcome to SmartBank AI";

  $("welcomeDescription").textContent = admin
    ? "Manage support operations and monitor demo activity."
    : "Your intelligent multilingual banking support assistant.";

  $("overviewHeading").textContent = admin
    ? "Support Overview"
    : "Your Overview";

  $("statOneLabel").textContent = admin ? "Demo Conversations" : "Demo Balance";

  $("statOne").textContent = admin ? chatCount : "₹85,000";

  $("statTwoLabel").textContent = admin ? "Demo Complaints" : "Transactions";

  $("statTwo").textContent = admin ? getComplaints().length : "12";

  $("statThreeLabel").textContent = admin ? "RAG Documents" : "Complaints";

  $("statThree").textContent = admin ? "8" : getComplaints().length;

  $("statFourLabel").textContent = "Languages";

  $("activityTitle").textContent = admin
    ? "Recent Support Activity"
    : "Recent Activity";

  renderActivity();
  renderComplaints();

  showPage("overview");
}

$("roleSelect").addEventListener("change", (event) => {
  switchRole(event.target.value);
});

// =====================================
// ACTIVITY AND TRANSACTIONS
// =====================================

function renderActivity() {
  const activity = $("activityList");

  const items =
    currentRole === "admin"
      ? [
          {
            name: "AI Support Service",
            info: "RAG banking assistant",
            amount: "Active",
          },
          {
            name: "Knowledge Base",
            info: "Indexed banking documents",
            amount: "8 files",
          },
          {
            name: "Language Support",
            info: "Multilingual configuration",
            amount: "6 languages",
          },
          {
            name: "Demo Complaints",
            info: "Local browser records",
            amount: getComplaints().length,
          },
        ]
      : sampleTransactions;

  activity.replaceChildren();

  items.forEach((item) => {
    const row = document.createElement("div");
    row.className = "activity-row";

    const details = document.createElement("div");

    const title = document.createElement("strong");
    title.textContent = item.name;

    const subtitle = document.createElement("small");
    subtitle.textContent = item.info || item.date;

    details.append(title, subtitle);

    const amount = document.createElement("span");
    amount.className = "activity-amount";
    amount.textContent = item.amount;

    row.append(details, amount);
    activity.appendChild(row);
  });
}

function renderTransactions() {
  const tbody = $("transactionTable");
  tbody.replaceChildren();

  sampleTransactions.forEach((item) => {
    const tr = document.createElement("tr");

    [item.name, item.date, item.category, item.amount].forEach((value) => {
      const td = document.createElement("td");
      td.textContent = value;
      tr.appendChild(td);
    });

    tbody.appendChild(tr);
  });
}

// =====================================
// COMPLAINT MANAGEMENT
// DEMO DATA ONLY
// =====================================

function renderComplaints() {
  const complaints = getComplaints();
  const tbody = $("complaintTable");

  tbody.replaceChildren();

  if (complaints.length === 0) {
    const tr = document.createElement("tr");
    const td = document.createElement("td");

    td.colSpan = 3;
    td.className = "table-empty";
    td.textContent = "No demo complaints registered yet.";

    tr.appendChild(td);
    tbody.appendChild(tr);
  } else {
    complaints.forEach((complaint) => {
      const tr = document.createElement("tr");

      [complaint.id, complaint.category, complaint.status].forEach((value) => {
        const td = document.createElement("td");
        td.textContent = value;
        tr.appendChild(td);
      });

      tbody.appendChild(tr);
    });
  }

  $("statThree").textContent =
    currentRole === "customer" ? complaints.length : "8";

  if (currentRole === "admin") {
    $("statTwo").textContent = complaints.length;
  }

  if ($("analyticsComplaints")) {
    $("analyticsComplaints").textContent = complaints.length;
  }
}

$("complaintForm").addEventListener("submit", (event) => {
  event.preventDefault();

  const name = $("customerName").value.trim();
  const category = $("complaintCategory").value;
  const message = $("complaintMessage").value.trim();

  if (!name || !category || !message) {
    $("complaintResult").textContent = "Please complete all required fields.";
    return;
  }

  const id = "SB-DEMO-" + Date.now().toString().slice(-8);

  const complaints = getComplaints();

  complaints.push({
    id,
    name,
    category,
    message,
    status: "Submitted",
    date: new Date().toISOString(),
  });

  saveComplaints(complaints);

  $("complaintResult").textContent =
    `Demo complaint submitted. Reference ID: ${id}. This record is stored only in this browser.`;

  $("complaintForm").reset();

  renderComplaints();
  renderActivity();
});

// =====================================
// LANGUAGE SETTINGS
// =====================================

const supportedLanguages = [
  "English",
  "Telugu",
  "Tamil",
  "Hindi",
  "Malayalam",
  "Kannada",
];

function applyWebsiteLanguage(language) {
  const words = translations[language];

  if (!words) return;

  // Translate dashboard navigation
  const navigation = {
    overview: "overview",
    assistant: "assistant",
    accounts: "accounts",
    cards: "cards",
    transactions: "transactions",
    complaints: "complaints",
    security: "security",
    knowledge: "knowledge",
    analytics: "analytics",
    settings: "settings",
  };

  document.querySelectorAll("[data-view]").forEach((button) => {
    const key = button.dataset.view;
    if (words[navigation[key]]) {
      button.textContent = words[navigation[key]];
    }
  });

  // Translate dashboard headings
  const textIds = {
    welcomeTitle: "welcome",
    welcomeDescription: "welcomeDescription",
    activityTitle: "recentActivity",
    statOneLabel: "accounts",
    statTwoLabel: "cards",
    statThreeLabel: "transactions",
    statFourLabel: "complaints",
  };

  Object.entries(textIds).forEach(([elementId, wordKey]) => {
    const element = document.getElementById(elementId);

    if (element && words[wordKey]) {
      element.textContent = words[wordKey];
    }
  });

  // Translate chat input and send button
  const chatInput = document.getElementById("chatInput");
  const sendButton = document.getElementById("sendButton");

  if (chatInput) {
    chatInput.placeholder = words.typeMessage;
  }

  if (sendButton) {
    sendButton.textContent = words.send;
  }

  // Translate complaint form
  const complaintTitle = document.querySelector("#complaints h2");
  if (complaintTitle) {
    complaintTitle.textContent = words.complaintTitle;
  }

  const customerName = document.getElementById("customerName");
  if (customerName) {
    customerName.placeholder = words.complaintName;
  }

  const complaintMessage = document.getElementById("complaintMessage");
  if (complaintMessage) {
    complaintMessage.placeholder = words.complaintMessage;
  }

  // Translate security heading
  const securityTitle = document.querySelector("#security h2");
  if (securityTitle) {
    securityTitle.textContent = words.securityTitle;
  }

  // Translate footer
  const footer = document.querySelector("footer");
  if (footer) {
    footer.textContent = words.footer;
  }

  // Update page title if the current page is selected
  const pageTitle = document.getElementById("pageTitle");
  const activePage = document.querySelector(".nav-item.active");

  if (pageTitle && activePage) {
    const key = activePage.dataset.view;
    if (words[key]) {
      pageTitle.textContent = words[key];
    }
  }
}

function updateLanguage(value) {
  if (!supportedLanguages.includes(value)) return;

  currentLanguage = value;

  $("globalLanguage").value = value;
  $("settingsLanguage").value = value;

  // Apply the selected language to the website
  applyWebsiteLanguage(value);

  // Remember the selected language
  localStorage.setItem("smartbank_language", value);
}
$("globalLanguage").addEventListener("change", (event) => {
  updateLanguage(event.target.value);
});

$("settingsLanguage").addEventListener("change", (event) => {
  updateLanguage(event.target.value);
});

// =====================================
// CHATBOT
// FASTAPI + EXISTING RAG PIPELINE
// =====================================

function addMessage(text, sender, sources = []) {
  const message = document.createElement("div");

  message.className =
    sender === "user" ? "message user-message" : "message bot-message";

  const avatar = document.createElement("div");
  avatar.className = "message-avatar";
  avatar.textContent = sender === "user" ? "U" : "S";

  const content = document.createElement("div");
  content.className = "message-content";

  const name = document.createElement("strong");
  name.textContent = sender === "user" ? "You" : "SmartBank AI";

  const paragraph = document.createElement("div");

  if (sender === "bot" && window.marked && window.DOMPurify) {
    paragraph.innerHTML = DOMPurify.sanitize(marked.parse(text));
  } else {
    paragraph.textContent = text;
  }

  content.append(name, paragraph);

  if (sources.length > 0) {
    const sourceBox = document.createElement("div");
    sourceBox.className = "message-sources";

    const heading = document.createElement("strong");
    heading.textContent = "Retrieved sources: ";

    sourceBox.append(heading, document.createTextNode(sources.join(", ")));

    content.appendChild(sourceBox);
  }

  message.append(avatar, content);

  $("chatMessages").appendChild(message);

  $("chatMessages").scrollTop = $("chatMessages").scrollHeight;
}

function showLoading() {
  const loading = document.createElement("div");

  loading.id = "loadingMessage";
  loading.className = "message bot-message";

  const avatar = document.createElement("div");
  avatar.className = "message-avatar";
  avatar.textContent = "S";

  const content = document.createElement("div");
  content.className = "message-content";
  content.textContent = "SmartBank AI is preparing your answer...";

  loading.append(avatar, content);
  $("chatMessages").appendChild(loading);
}

function removeLoading() {
  $("loadingMessage")?.remove();
}

async function sendMessage(question) {
  const cleanQuestion = question.trim();

  if (!cleanQuestion || waiting) return;

  const sensitivePattern =
    /\b(otp|cvv|pin|password)\s*(is|:|=)?\s*[A-Za-z0-9@#$!_-]{3,}/i;

  if (sensitivePattern.test(cleanQuestion)) {
    addMessage(
      "For your safety, do not share OTPs, PINs, CVVs or passwords.",
      "bot",
    );

    return;
  }

  waiting = true;

  addMessage(cleanQuestion, "user");

  $("chatInput").value = "";
  $("sendButton").disabled = true;
  $("sendButton").textContent = "Thinking...";

  showLoading();

  try {
    const previousHistory = chatHistory.slice(-6);

    const response = await fetch(`${API_URL}/api/chat`, {
      method: "POST",

      headers: {
        "Content-Type": "application/json",
      },

      body: JSON.stringify({
        question: cleanQuestion,

        language: currentLanguage,

        chat_history: previousHistory,
      }),
    });

    if (!response.ok) {
      const error = await response.json().catch(() => ({}));

      throw new Error(error.detail || "Unable to process your request.");
    }

    const data = await response.json();

    addMessage(data.answer, "bot", data.sources || []);

    speakAssistantResponse(data.answer);

    chatHistory.push(
      { role: "user", content: cleanQuestion },
      { role: "assistant", content: data.answer },
    );

    chatCount++;

    $("analyticsChats").textContent = chatCount;

    if (currentRole === "admin") {
      $("statOne").textContent = chatCount;
    }
  } catch (error) {
    console.error(error);

    addMessage(
      "Unable to connect to SmartBank AI. Please check whether FastAPI is running on port 8000.",
      "bot",
    );
  } finally {
    removeLoading();

    waiting = false;

    $("sendButton").disabled = false;
    $("sendButton").textContent = "Send ➤";

    $("chatInput").focus();
  }
}

$("chatForm").addEventListener("submit", (event) => {
  event.preventDefault();

  sendMessage($("chatInput").value);
});

document.querySelectorAll(".suggestion-chip").forEach((button) => {
  button.addEventListener("click", () => {
    sendMessage(button.dataset.question);
  });
});

// =====================================
// ADMIN ANALYTICS
// =====================================

function renderCharts() {
  if (!window.Chart) return;

  const complaints = getComplaints();

  $("analyticsChats").textContent = chatCount;
  $("analyticsComplaints").textContent = complaints.length;

  const conversationCanvas = $("conversationChart");
  const complaintCanvas = $("complaintChart");

  if (conversationChart) {
    conversationChart.destroy();
  }

  if (complaintChart) {
    complaintChart.destroy();
  }

  conversationChart = new Chart(conversationCanvas, {
    type: "bar",

    data: {
      labels: ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
      datasets: [
        {
          label: "Illustrative conversations",
          data: [12, 18, 15, 22, 17, 25, chatCount],
          backgroundColor: "#20d5c7",
          borderRadius: 7,
        },
      ],
    },

    options: {
      responsive: true,
      plugins: {
        legend: {
          labels: {
            color: "#dbe8f4",
          },
        },
      },
      scales: {
        x: {
          ticks: { color: "#91a7ba" },
          grid: { color: "#1b3a4f" },
        },
        y: {
          ticks: { color: "#91a7ba" },
          grid: { color: "#1b3a4f" },
          beginAtZero: true,
        },
      },
    },
  });

  const counts = {};

  complaints.forEach((item) => {
    counts[item.category] = (counts[item.category] || 0) + 1;
  });

  const labels = Object.keys(counts);

  complaintChart = new Chart(complaintCanvas, {
    type: "doughnut",

    data: {
      labels: labels.length ? labels : ["No complaints yet"],
      datasets: [
        {
          data: labels.length ? labels.map((label) => counts[label]) : [1],
          backgroundColor: [
            "#20d5c7",
            "#37d1ed",
            "#4385c7",
            "#9c85dc",
            "#36d69b",
            "#e3b35e",
          ],
          borderWidth: 0,
        },
      ],
    },

    options: {
      responsive: true,
      plugins: {
        legend: {
          position: "bottom",
          labels: {
            color: "#dbe8f4",
          },
        },
      },
    },
  });
}

// =====================================
// API STATUS
// =====================================

async function checkAPIStatus() {
  try {
    const response = await fetch(`${API_URL}/api/health`);

    if (!response.ok) {
      throw new Error("API unavailable");
    }

    const data = await response.json();

    if (data.rag_initialized) {
      $("systemStatus").textContent = "Connected · RAG ready";
    } else {
      $("systemStatus").textContent = "Initializing...";
    }
  } catch {
    $("systemStatus").textContent = "Backend disconnected";
  }
}

// =====================================
// INITIALIZATION
// =====================================

// =====================================
// INITIALIZATION
// =====================================

renderTransactions();
renderActivity();
renderComplaints();

$("settingsLanguage").value = currentLanguage;
$("globalLanguage").value = currentLanguage;

// Apply the saved language when website opens
applyWebsiteLanguage(currentLanguage);

switchRole("customer");

checkAPIStatus();

console.log("SmartBank AI Dashboard Initialized");

// =====================================
// SMARTBANK AI VOICE ASSISTANT
// =====================================

const voiceLanguageCodes = {
  English: "en-IN",
  Telugu: "te-IN",
  Tamil: "ta-IN",
  Hindi: "hi-IN",
  Malayalam: "ml-IN",
  Kannada: "kn-IN",
};

const SpeechRecognition =
  window.SpeechRecognition || window.webkitSpeechRecognition;

let voiceRecognition = null;
let isListening = false;

const voiceButton = document.getElementById("voiceButton");

// Convert spoken questions into text
if (voiceButton && SpeechRecognition) {
  voiceRecognition = new SpeechRecognition();

  voiceRecognition.continuous = false;
  voiceRecognition.interimResults = false;

  voiceButton.addEventListener("click", () => {
    if (isListening) {
      voiceRecognition.stop();
      return;
    }

    voiceRecognition.lang = voiceLanguageCodes[currentLanguage] || "en-IN";

    try {
      voiceRecognition.start();
    } catch (error) {
      console.log("Voice recognition:", error);
    }
  });

  voiceRecognition.onstart = () => {
    isListening = true;
    voiceButton.classList.add("listening");
    voiceButton.textContent = "⏹️";
    voiceButton.title = "Stop listening";
  };

  voiceRecognition.onresult = (event) => {
    const spokenText = event.results[0][0].transcript;

    $("chatInput").value = spokenText;

    // Send recognized speech to the existing AI chatbot
    sendMessage(spokenText);
  };

  voiceRecognition.onerror = (event) => {
    console.error("Voice recognition error:", event.error);

    if (event.error === "not-allowed") {
      alert("Please allow microphone access in your browser.");
    } else if (event.error === "no-speech") {
      console.log("No speech detected. Please try again.");
    }
  };

  voiceRecognition.onend = () => {
    isListening = false;
    voiceButton.classList.remove("listening");
    voiceButton.textContent = "🎤";
    voiceButton.title = "Speak your question";
  };
} else if (voiceButton) {
  voiceButton.disabled = true;
  voiceButton.title = "Speech recognition is not supported by this browser";
}

// Speak the AI response aloud
function speakAssistantResponse(answer) {
  if (!("speechSynthesis" in window)) {
    console.log("Speech output is not supported.");
    return;
  }

  window.speechSynthesis.cancel();

  const speech = new SpeechSynthesisUtterance(answer);

  speech.lang = voiceLanguageCodes[currentLanguage] || "en-IN";
  speech.rate = 0.95;
  speech.pitch = 1;

  const availableVoices = window.speechSynthesis.getVoices();

  const selectedVoice = availableVoices.find((voice) =>
    voice.lang
      .toLowerCase()
      .startsWith(speech.lang.split("-")[0].toLowerCase()),
  );

  if (selectedVoice) {
    speech.voice = selectedVoice;
  }

  window.speechSynthesis.speak(speech);
}
