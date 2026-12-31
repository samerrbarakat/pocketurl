const form = document.querySelector("#shorten-form");
const urlInput = document.querySelector("#url");
const shortenButton = document.querySelector("#shorten-button");
const message = document.querySelector("#message");
const result = document.querySelector("#result");
const shortLink = document.querySelector("#short-link");
const copyButton = document.querySelector("#copy-button");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  message.textContent = "";
  result.hidden = true;
  shortenButton.disabled = true;

  try {
    showLink(await createLink(urlInput.value));
  } catch (error) {
    message.textContent = error.message;
  } finally {
    shortenButton.disabled = false;
  }
});

copyButton.addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText(shortLink.href);
    message.textContent = "";
    copyButton.textContent = "Copied";
  } catch {
    message.textContent = "Couldn't copy the link. Select it and copy it yourself.";
  }
});

async function createLink(url) {
  let response;
  try {
    response = await fetch("/api/links", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ url }),
    });
  } catch {
    throw new Error("Can't reach the server. Please try again.");
  }

  const data = await response.json().catch(() => null);
  if (response.ok && data) {
    return data.short_url;
  }
  const reason = data?.detail;
  throw new Error(typeof reason === "string" ? reason : "Something went wrong. Please try again.");
}

function showLink(shortUrl) {
  shortLink.href = shortUrl;
  shortLink.textContent = shortUrl;
  copyButton.textContent = "Copy";
  result.hidden = false;
}
