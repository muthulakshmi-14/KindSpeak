chrome.runtime.onMessage.addListener((msg, sender, sendResponse) => {
  if (msg.action === "scanText") {
    const text = document.body.innerText;
    sendResponse({ text });
  }
});
document.getElementById("check").addEventListener("click", () => {
  chrome.tabs.query({ active: true, currentWindow: true }, ([tab]) => {
    chrome.tabs.sendMessage(tab.id, { action: "scanText" }, (response) => {
      fetch("https://your-backend-url.com/analyze", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: response.text }),
      })
        .then((res) => res.json())
        .then((data) => {
          document.getElementById("result").innerText = JSON.stringify(data);
        });
    });
  });
});
