const backendUrl = "http://127.0.0.1:8000";
let currentPatternId = 0;
let userId = "user1";

// Fetch pattern from backend
async function loadPattern(id) {
  const res = await fetch(`${backendUrl}/data/dsa_patterns?pattern_id=${id}`);
  if (!res.ok) {
      console.error("Pattern fetch failed", res.status);
      return;
  }
  const data = await res.json();
  console.log(data.pattern.title, data.pattern.description);

  // Optionally render in HTML
  document.getElementById("pattern").innerText = data.pattern.pattern;
document.getElementById("mental-model").innerText = data.pattern.mental_model;
document.getElementById("common-mistake").innerText = data.pattern.common_mistake;
document.getElementById("problem").innerText = data.pattern.problem;


document.getElementById("code-editor") // for code input
document.getElementById("run-btn") // for executing code
document.getElementById("output") // for showing results
document.getElementById("reflection") // for user reflection
document.getElementById("submit-reflection") // for posting reflection

}
// Run code via backend
async function runCode() {
  const code = document.getElementById("code-editor").value;
  const res = await fetch(`${backendUrl}/run/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ code })
  });
  const data = await res.json();
  document.getElementById("output").innerText = data.output || data.error;
}

// Submit reflection and update progress
async function submitReflection() {
  const reflectionText = document.getElementById("reflection").value;
  await fetch(`${backendUrl}/reflect/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      user_id: userId,
      pattern_id: currentPatternId,
      reflection_text: reflectionText
    })
  });
  alert("Reflection saved!");
  loadProgress();
}

// Load user progress
async function loadProgress() {
  const res = await fetch(`${backendUrl}/reflect/`);
  const data = await res.json();
  const userProgress = data.filter(r => r.user_id === userId).map(r => r.pattern_id);
  document.getElementById("progress").innerText = `Completed patterns: ${userProgress.join(", ")}`;
}

// Event listeners
document.getElementById("run-btn").addEventListener("click", runCode);
document.getElementById("submit-reflection").addEventListener("click", submitReflection);

// Initial load
loadPattern(currentPatternId);
loadProgress();
