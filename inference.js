const FEATURE_NAMES = ["study_hours_per_week","attendance_percent","previous_sem_cgpa","sleep_hours_per_night","extracurricular"];
let forest = null;
let modelMetrics = null;

async function loadForest() {
  const response = await fetch("artifacts/random_forest_model.json.gz.b64?v=20261210-2", { cache: "reload" });
  if (!response.ok) throw new Error("The trained model artifact could not be loaded (HTTP " + response.status + ").");
  const encoded = (await response.text()).trim();
  let binary;
  try { binary = Uint8Array.from(atob(encoded), char => char.charCodeAt(0)); }
  catch (error) { throw new Error("The trained model artifact is not valid Base64. Please refresh the published model."); }
  if (!("DecompressionStream" in window)) throw new Error("This browser cannot decompress the model artifact. Please use an up-to-date browser.");
  let parsed;
  try {
    const stream = new Blob([binary]).stream().pipeThrough(new DecompressionStream("gzip"));
    parsed = JSON.parse(await new Response(stream).text());
  } catch (error) {
    throw new Error("The trained model file is invalid or incomplete. Refresh the site after the latest model build.");
  }
  if (parsed.model_type !== "sklearn.ensemble.RandomForestRegressor" ||
      parsed.format_version !== 1 || !Array.isArray(parsed.trees) ||
      parsed.feature_names.join("|") !== FEATURE_NAMES.join("|") ||
      parsed.trees.length !== parsed.estimator_count) {
    throw new Error("The trained model artifact is invalid or incomplete.");
  }
  return parsed;
}

async function loadMetrics() {
  const response = await fetch("artifacts/metrics.json", { cache: "no-store" });
  if (!response.ok) throw new Error("Evaluation metrics could not be loaded.");
  return response.json();
}

function predictTree(tree, features) {
  let node = 0;
  while (tree.left[node] !== -1) {
    const featureIndex = tree.feature[node];
    node = features[featureIndex] <= tree.threshold[node] ? tree.left[node] : tree.right[node];
  }
  return tree.value[node];
}

function predictWithForest(profile) {
  const values = [
    profile.study_hours_per_week,
    profile.attendance_percent,
    profile.previous_sem_cgpa,
    profile.sleep_hours_per_night,
    profile.extracurricular === "Yes" ? 1 : 0
  ];
  const total = forest.trees.reduce((sum, tree) => sum + predictTree(tree, values), 0);
  return Math.max(0, Math.min(100, total / forest.trees.length));
}

function showTips(profile) {
  const tips = [];
  if (profile.sleep_hours_per_night < 6) tips.push("Your entered sleep duration is below 6 hours. Consistent rest supports learning and concentration.");
  if (profile.attendance_percent < 75) tips.push("Review missed class material and consider a practical plan for attending upcoming classes.");
  if (profile.study_hours_per_week < 10) tips.push("Try a manageable weekly study schedule with regular revision sessions.");
  if (profile.previous_sem_cgpa < 6) tips.push("Identify difficult foundational topics and practise them in short, focused sessions.");
  if (!tips.length) tips.push("Maintain a sustainable routine and review your understanding regularly.");
  document.getElementById("tips").innerHTML = tips.slice(0, 2).map(t => '<div class="tip"></div>').join("");
  [...document.querySelectorAll("#tips .tip")].forEach((el, i) => { el.textContent = tips.slice(0, 2)[i]; });
}

function renderMetrics(metrics) {
  document.getElementById("metricMae").textContent = Number(metrics.mae).toFixed(2);
  document.getElementById("metricRmse").textContent = Number(metrics.rmse).toFixed(2);
  document.getElementById("metricR2").textContent = Number(metrics.r2).toFixed(3);
  document.getElementById("avgLabel").textContent = Number(metrics.synthetic_mean_score).toFixed(1);
  document.getElementById("avgBar").style.width = Number(metrics.synthetic_mean_score) + "%";
}

function renderPrediction() {
  if (!forest || !modelMetrics) return;
  const profile = {
    study_hours_per_week: Number(document.getElementById("study").value),
    attendance_percent: Number(document.getElementById("attendance").value),
    previous_sem_cgpa: Number(document.getElementById("cgpa").value),
    sleep_hours_per_night: Number(document.getElementById("sleep").value),
    extracurricular: document.getElementById("extra").value
  };
  const score = predictWithForest(profile);
  document.getElementById("score").textContent = score.toFixed(1);
  document.getElementById("yourLabel").textContent = score.toFixed(1);
  document.getElementById("yourBar").style.width = score + "%";
  const status = document.getElementById("status");
  if (score >= 75) { status.textContent = "DISTINCTION RANGE"; status.className = "pill"; }
  else if (score >= 40) { status.textContent = "PASS RANGE"; status.className = "pill pass"; }
  else { status.textContent = "BELOW PASS RANGE"; status.className = "pill below"; }
  showTips(profile);
}

const ids = ["study", "attendance", "cgpa", "sleep"];
const formats = {study:v=>`${v} hrs`, attendance:v=>`${v}%`, cgpa:v=>Number(v).toFixed(1), sleep:v=>`${v} hrs`};
ids.forEach(id => {
  const element = document.getElementById(id);
  element.addEventListener("input", () => {
    document.getElementById(id + "Val").textContent = formats[id](element.value);
    renderPrediction();
  });
});
document.getElementById("extra").addEventListener("change", renderPrediction);
document.getElementById("predict").addEventListener("click", renderPrediction);

(async function initialise() {
  const button = document.getElementById("predict");
  const status = document.getElementById("modelStatus");
  button.disabled = true;
  try {
    [forest, modelMetrics] = await Promise.all([loadForest(), loadMetrics()]);
    renderMetrics(modelMetrics);
    status.textContent = "Trained Random Forest loaded · " + forest.estimator_count + " trees";
    status.className = "model-status ready";
    button.disabled = false;
    renderPrediction();
  } catch (error) {
    status.textContent = error.message + " Run the training steps in the README and publish the generated artifact.";
    status.className = "model-status error";
    console.error(error);
  }
})();
