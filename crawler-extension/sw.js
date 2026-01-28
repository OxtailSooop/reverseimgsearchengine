chrome.webRequest.onCompleted.addListener(async (details) => {
    // TODO: Filter out reserved IP Addresses
    let url = new URL(details.url);
    await fetch("http://127.0.0.1:5000/api/addImageUrl", {method: "POST", body: JSON.stringify({url: url.toString()})})
}, {urls: ["<all_urls>"], types: ["image"]})