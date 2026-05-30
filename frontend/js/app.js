function switchTab(tabId) {
    // Manages selection state markers across sidebar menu items
    document.querySelectorAll('.nav-item').forEach(item => item.classList.remove('active'));
    if (event) event.currentTarget.classList.add('active');

    const title = document.getElementById("view-title");
    const panel = document.getElementById("data-view-panel");

    // Routes layout views to the correct dynamic data pipeline
    if (tabId === 'materials') {
        title.textContent = "Course Notes & Videos";
        fetchCourseMaterials();
    } else if (tabId === 'quizzes') {
        title.textContent = "Online Quizzes";
        fetchQuizQuestions();
    } else if (tabId === 'attendance') {
        title.textContent = "Attendance Tracking Logs";
        fetchAttendanceLogs();
    } else if (tabId === 'forum') {
        title.textContent = "Academic Discussion Forum";
        fetchForumMessages();
    } else {
        // FIXED: Now loads your short progress tracking meters right on the landing page
        title.textContent = "Dashboard Analytics";
        loadProgressTrackingDashboard();
    }
}

function checkAnswer(selectedElement, correctAnswer, chosenLetter) {
    const siblingRows = selectedElement.parentElement.querySelectorAll('.data-row');
    siblingRows.forEach(row => row.style.pointerEvents = 'none'); // Lock clicking after selection

    if (chosenLetter === correctAnswer) {
        selectedElement.style.borderColor = "var(--green)";
        selectedElement.style.background = "rgba(34, 197, 94, 0.1)";
        selectedElement.innerHTML += " <span style='color:var(--green); float:right;'>Correct! ✓</span>";
    } else {
        selectedElement.style.borderColor = "var(--red)";
        selectedElement.style.background = "rgba(239, 68, 68, 0.1)";
        selectedElement.innerHTML += " <span style='color:var(--red); float:right;'>Wrong ✗</span>";
        
        // Highlight the correct alternative option box row automatically
        siblingRows.forEach(row => {
            if (row.textContent.trim().startsWith(correctAnswer)) {
                row.style.borderColor = "var(--green)";
                row.style.background = "rgba(34, 197, 94, 0.1)";
            }
        });
    }
}
