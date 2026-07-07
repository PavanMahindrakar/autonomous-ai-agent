const generateButton = document.getElementById("generate-btn");
const requestInput = document.getElementById("request");

const taskList = document.getElementById("task-list");
const metadata = document.getElementById("metadata");
const documentPath = document.getElementById("document-path");

const statusMessage = document.getElementById("status-message");
const downloadLink = document.getElementById("download-link");

const loadingOverlay = document.getElementById("loading-overlay");
const loadingStatus = document.getElementById("loading-status");

const summary = document.getElementById("summary");


generateButton.addEventListener("click", async () => {

    const request = requestInput.value.trim();

    if (!request) {
        alert("Please enter a request.");
        return;
    }

    generateButton.disabled = true;
    generateButton.innerText = "Generating...";

    downloadLink.style.display = "none";

    loadingOverlay.style.display = "flex";

    loadingStatus.innerText =
        "Planner is creating execution plan...";

    statusMessage.innerText =
        "🧠 Planner is generating tasks...";

    taskList.innerHTML =
        "<li>Generating execution plan...</li>";

    metadata.innerHTML = `
        <p>Total Tasks: -</p>
        <p>Completed: -</p>
        <p>Failed: -</p>
        <p>Execution Time: -</p>
    `;

    summary.innerHTML = "Waiting...";

    documentPath.innerHTML = "Generating document...";

    try {

        const response = await fetch("/agent", {

            method: "POST",

            headers: {
                "Content-Type": "application/json",
            },

            body: JSON.stringify({
                request: request,
            }),

        });

        const data = await response.json();

        if (!response.ok) {

            loadingOverlay.style.display = "none";

            alert(data.detail || "Something went wrong.");

            return;

        }

        loadingStatus.innerText =
            "Generating Word document...";

        statusMessage.innerText =
            "✅ Document generated successfully.";

        renderExecutionPlan(data.plan.tasks);

        renderMetadata(data.metadata);

        renderSummary(data.metadata);

        renderDocument(data.document_path);

    }

    catch (error) {

        console.error(error);

        loadingOverlay.style.display = "none";

        alert("Unable to connect to the server.");

    }

    finally {

        loadingOverlay.style.display = "none";

        generateButton.disabled = false;

        generateButton.innerText =
            "🚀 Generate Document";

    }

});


function renderExecutionPlan(tasks) {

    taskList.innerHTML = "";

    tasks.forEach(task => {

        const li = document.createElement("li");

        li.className = "task-item";

        li.innerHTML = `
            <strong>${task.id}. ${task.title}</strong>
            <br>
            <small>${task.reason}</small>
        `;

        taskList.appendChild(li);

    });

}


function renderMetadata(meta) {

    metadata.innerHTML = `

        <div class="metadata-item">
            📋 Total Tasks:
            <strong>${meta.total_tasks}</strong>
        </div>

        <div class="metadata-item">
            ✅ Completed:
            <strong>${meta.completed_tasks}</strong>
        </div>

        <div class="metadata-item">
            ❌ Failed:
            <strong>${meta.failed_tasks}</strong>
        </div>

        <div class="metadata-item">
            ⏱ Execution Time:
            <strong>${meta.execution_time_seconds} sec</strong>
        </div>

    `;

}


function renderSummary(meta) {

    summary.innerHTML = `

        <p>
            🧠 Planner generated
            <strong>${meta.total_tasks}</strong>
            executable tasks.
        </p>

        <br>

        <p>
            ⚙️ Executor successfully completed
            <strong>${meta.completed_tasks}</strong>
            tasks.
        </p>

        <br>

        <p>
            📄 Word document generated successfully.
        </p>

    `;

}


function renderDocument(path) {

    documentPath.innerHTML = `
        ✅ Document Generated Successfully
        <br><br>
        ${path}
    `;

    downloadLink.style.display = "inline-block";

    downloadLink.href = "/" + path.replace(/\\/g, "/");

}