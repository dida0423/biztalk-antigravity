const API_BASE = window.location.protocol === "file:" ? "http://localhost:8000" : "";

const targetButtons = document.querySelectorAll(".target-btn");
const inputText = document.getElementById("inputText");
const outputText = document.getElementById("outputText");
const convertBtn = document.getElementById("convertBtn");
const convertBtnLabel = convertBtn.querySelector(".btn-label");
const copyBtn = document.getElementById("copyBtn");
const statusMsg = document.getElementById("statusMsg");

function setStatus(message, isError = false) {
  statusMsg.textContent = message;
  statusMsg.classList.toggle("error", isError);
}

function setLoading(isLoading) {
  convertBtn.disabled = isLoading;
  convertBtn.classList.toggle("loading", isLoading);
  convertBtnLabel.textContent = isLoading ? "변환 중..." : "변환하기";
}

function getSelectedTarget() {
  return document.querySelector(".target-btn.active")?.dataset.target || "";
}

targetButtons.forEach((btn) => {
  btn.addEventListener("click", () => {
    targetButtons.forEach((other) => {
      other.classList.remove("active");
      other.setAttribute("aria-pressed", "false");
    });
    btn.classList.add("active");
    btn.setAttribute("aria-pressed", "true");
  });
});

async function convertTone() {
  const text = inputText.value.trim();
  const target = getSelectedTarget();

  if (!text) {
    setStatus("변환할 내용을 입력해 주세요.", true);
    inputText.focus();
    return;
  }

  if (!target) {
    setStatus("받는 사람을 선택해 주세요.", true);
    return;
  }

  setStatus("");
  setLoading(true);

  try {
    const response = await fetch(`${API_BASE}/api/convert`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text, target_audience: target }),
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.detail || "변환 요청을 처리하지 못했습니다.");
    }

    outputText.value = data.converted_text;
    copyBtn.disabled = !data.converted_text;
    copyBtn.textContent = "복사하기";
  } catch (error) {
    setStatus(error.message || "변환 중 오류가 발생했습니다. 잠시 후 다시 시도해 주세요.", true);
  } finally {
    setLoading(false);
  }
}

async function copyResult() {
  const text = outputText.value;
  if (!text) return;

  try {
    await navigator.clipboard.writeText(text);
    copyBtn.textContent = "복사됨";
    setTimeout(() => {
      copyBtn.textContent = "복사하기";
    }, 2000);
  } catch {
    outputText.select();
    document.execCommand("copy");
    copyBtn.textContent = "복사됨";
    setTimeout(() => {
      copyBtn.textContent = "복사하기";
    }, 2000);
  }
}

convertBtn.addEventListener("click", convertTone);
copyBtn.addEventListener("click", copyResult);
