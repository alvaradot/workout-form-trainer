let currentExerciseId = null;
let accumulatedAnswers = {};
let isFollowupPhase = false;

async function selectExercise(exerciseId) {
  currentExerciseId = exerciseId;
  accumulatedAnswers = {};
  isFollowupPhase = false;

  const res = await fetch(`/api/questions/${exerciseId}`);
  const data = await res.json();

  document.getElementById("question-title").textContent = `${data.exercise.name} — Form Diagnostic`;
  renderQuestions(data.questions);

  document.getElementById("screen-select").classList.add("hidden");
  document.getElementById("screen-results").classList.add("hidden");
  document.getElementById("screen-questions").classList.remove("hidden");
}

function renderQuestions(questions) {
  const container = document.getElementById("questions-container");
  container.innerHTML = "";

  questions.forEach((q, idx) => {
    const div = document.createElement("div");
    div.className = "question-item";
    div.innerHTML = `
      <p>${idx + 1}. ${q.text}</p>
      <div class="radio-group">
        <label><input type="radio" name="${q.question_id}" value="true" required /> Yes</label>
        <label><input type="radio" name="${q.question_id}" value="false" required /> No</label>
      </div>
    `;
    container.appendChild(div);
  });
}

async function submitAnswers(event) {
  event.preventDefault();
  const formData = new FormData(event.target);

  for (const [key, val] of formData.entries()) {
    accumulatedAnswers[key] = val === "true";
  }

  const res = await fetch("/api/evaluate", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      exercise_id: currentExerciseId,
      answers: accumulatedAnswers,
      followup_submitted: isFollowupPhase
    })
  });

  const data = await res.json();

  if (data.needs_followup) {
    isFollowupPhase = true;
    renderQuestions(data.followup_questions);
    return;
  }

  renderResults(data);
}

function renderMediaSlot(mediaObj, label, badgeClass) {
  let content = `<div class="placeholder-text">${mediaObj.placeholder_label}</div>`;
  if (mediaObj.exists) {
    content = mediaObj.media_type === "video"
      ? `<video src="${mediaObj.url}" controls loop muted></video>`
      : `<img src="${mediaObj.url}" alt="${label}" />`;
  }
  return `
    <div class="media-box">
      <div class="${badgeClass}">${label}</div>
      ${content}
    </div>
  `;
}

function renderResults(data) {
  document.getElementById("screen-questions").classList.add("hidden");
  document.getElementById("screen-results").classList.remove("hidden");
  const container = document.getElementById("results-container");

  if (data.safety_alert) {
    const cls = data.safety_alert.alert_type === "CRITICAL_PAIN" ? "alert-critical" : "alert-cramp";
    container.innerHTML = `
      <div class="${cls}">
        <h3>${data.safety_alert.title}</h3>
        <p>${data.safety_alert.message}</p>
      </div>
    `;
    return;
  }

  const report = data.report;
  if (report.status === "NO_FAULTS_DETECTED") {
    container.innerHTML = `<p style="color: var(--success); font-weight: 600;">${report.summary}</p>`;
    return;
  }

  let html = `<p class="subtitle">${report.summary}</p>`;
  report.diagnoses.forEach((d) => {
    html += `
      <div class="diagnosis-card">
        <h3>Priority #${d.priority_rank}: ${d.fault}</h3>
        <p><strong>Likely Cause:</strong> ${d.cause}</p>
        <p><strong>Recommended Correction:</strong> ${d.correction}</p>
        <div class="media-compare">
          ${renderMediaSlot(d.comparison_media.correct, "✓ Proper Form", "badge-good")}
          ${renderMediaSlot(d.comparison_media.incorrect, "✕ Common Mistake", "badge-bad")}
        </div>
      </div>
    `;
  });
  container.innerHTML = html;
}

function resetApp() {
  document.getElementById("screen-questions").classList.add("hidden");
  document.getElementById("screen-results").classList.add("hidden");
  document.getElementById("screen-select").classList.remove("hidden");
}