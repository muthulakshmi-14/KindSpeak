chrome.runtime.onMessage.addListener((msg, sender, sendResponse) => {
  if (msg.action === "scanText") {
    const text = document.body.innerText;
    sendResponse({ text });
  }
});
