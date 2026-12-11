const requirementInput = document.getElementById("requirementInput");
const analyzeButton = document.getElementById("analyzeButton");
const characterCount = document.getElementById("characterCount");
const statusMessage = document.getElementById("statusMessage");

const resultsSection = document.getElementById("resultsSection");
const findingsContainer = document.getElementById("findingsContainer");


requirementInput.addEventListener("input", () => {
    characterCount.textContent =
        `${requirementInput.value.length} / 10,000 characters`;
});


analyzeButton.addEventListener("click", analyzeRequirement);


async function analyzeRequirement() {
    const requirement = requirementInput.value;

    if (!requirement.trim()) {
        statusMessage.textContent = "Please enter a requirement first.";
        statusMessage.style.color = "#dc2626";
        return;
    }

    analyzeButton.disabled = true;
    analyzeButton.textContent = "Analyzing...";
    statusMessage.textContent = "Analyzing your requirement...";
    statusMessage.style.color = "#4338ca";

    resultsSection.hidden = true;

    try {
        const response = await fetch("/analyze", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ requirement })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.message || "Analysis failed.");
        }

        displayResults(data);

        statusMessage.textContent = "Analysis completed successfully.";
        statusMessage.style.color = "#15803d";

    } catch (error) {
        statusMessage.textContent = error.message;
        statusMessage.style.color = "#dc2626";

    } finally {
        analyzeButton.disabled = false;
        analyzeButton.textContent = "Analyze Requirement →";
    }
}


function displayResults(data) {
    document.getElementById("summaryText").textContent = data.summary;

    document.getElementById("resultStatus").textContent = data.status;

    document.getElementById("findingCount").textContent =
        `${data.findings.length} finding(s)`;

    findingsContainer.replaceChildren();

    data.findings.forEach((finding, index) => {
        const card = document.createElement("article");
        card.className = "finding-card";

        const heading = document.createElement("h3");
        heading.textContent = `${index + 1}. "${finding.original_text}"`;

        const category = document.createElement("span");
        category.className = "category";
        category.textContent = finding.category;

        const explanation = document.createElement("p");
        explanation.textContent = `Explanation: ${finding.explanation}`;

        const evidence = document.createElement("p");
        evidence.textContent = `Evidence: ${finding.evidence}`;

        const questionHeading = document.createElement("p");
        questionHeading.textContent = "Clarification questions:";

        const questionList = document.createElement("ul");

        finding.clarification_questions.forEach(question => {
            const item = document.createElement("li");
            item.textContent = question;
            questionList.appendChild(item);
        });

        card.append(
            heading,
            category,
            explanation,
            evidence,
            questionHeading,
            questionList
        );

        findingsContainer.appendChild(card);
    });

    document.getElementById("uncertaintyLevel").textContent =
        `Level: ${data.uncertainty.level}`;

    document.getElementById("uncertaintyReason").textContent =
        data.uncertainty.reason;

    const limitationsList = document.getElementById("limitationsList");
    limitationsList.replaceChildren();

    data.limitations.forEach(limitation => {
        const item = document.createElement("li");
        item.textContent = limitation;
        limitationsList.appendChild(item);
    });

    resultsSection.hidden = false;

    resultsSection.scrollIntoView({
        behavior: "smooth",
        block: "start"
    });
}
