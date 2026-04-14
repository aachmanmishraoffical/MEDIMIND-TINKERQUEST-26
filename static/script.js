const form = document.getElementById("predict-form");
const resultCard = document.getElementById("result-card");
const resultTitle = document.getElementById("result-title");
const resultText = document.getElementById("result-text");
const meterFill = document.getElementById("meter-fill");
const probabilityValue = document.getElementById("probability-value");
const featureList = document.getElementById("feature-list");
const sexInput = document.querySelector("input[name=\"Sex\"]");
const genderButtons = document.querySelectorAll(".gender-button");
const pregnancyWrapper = document.querySelector(".pregnancy-field");
const pregnancyInput = document.getElementById("pregnancy-input");
const pregnancyHidden = document.getElementById("pregnancy-hidden");

let selectedSex = sexInput.value;

genderButtons.forEach((button) => {
  button.addEventListener("click", () => {
    genderButtons.forEach((item) => item.classList.remove("active"));
    button.classList.add("active");
    selectedSex = button.dataset.gender;
    sexInput.value = selectedSex;

    if (selectedSex === "Male") {
      pregnancyWrapper.classList.add("hidden-field");
      pregnancyInput.disabled = true;
      pregnancyHidden.disabled = false;
      pregnancyHidden.value = "0";
    } else {
      pregnancyWrapper.classList.remove("hidden-field");
      pregnancyInput.disabled = false;
      pregnancyHidden.disabled = true;
      pregnancyHidden.value = "";
    }
  });
});

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const formData = new FormData(form);
  const payload = {};

  for (const [key, value] of formData.entries()) {
    payload[key] = value.trim();
  }

  setLoadingState(true);
  try {
    const response = await fetch("/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });

    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.error || "Unable to process prediction.");
    }

    updateResult(data, selectedSex);
  } catch (error) {
    showError(error.message);
  } finally {
    setLoadingState(false);
  }
});

function updateResult(data, sex) {
  resultCard.classList.remove("high", "low");
  resultCard.classList.add(data.risk_type);
  resultTitle.textContent = data.risk;
  resultText.textContent = `Profile: ${sex}. Estimated diabetes probability is ${data.probability}% based on your inputs.`;
  meterFill.style.width = `${data.probability}%`;
  probabilityValue.textContent = `${data.probability}%`;

  if (data.feature_importance && data.feature_importance.length) {
    featureList.innerHTML = data.feature_importance
      .map(
        (item) =>
          `<li><span>${item.feature}</span><span>${item.importance}%</span></li>`
      )
      .join("\n");
  } else {
    featureList.innerHTML = `<li>No additional feature insights available.</li>`;
  }
}

function showError(message) {
  resultCard.classList.remove("high", "low");
  resultTitle.textContent = "Prediction error";
  resultText.textContent = message;
  meterFill.style.width = "0%";
  probabilityValue.textContent = "N/A";
  featureList.innerHTML = `<li>${message}</li>`;
}

function setLoadingState(isLoading) {
  const button = form.querySelector("button");
  button.disabled = isLoading;
  button.textContent = isLoading ? "Predicting…" : "Predict";
}
