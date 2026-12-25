

// Switch between application sections
function showSection(sectionId) {

    const sections = document.querySelectorAll(".page-section");

    sections.forEach(function(section) {
        section.classList.remove("active");
    });

    const selectedSection = document.getElementById(sectionId);

    if (selectedSection) {
        selectedSection.classList.add("active");
        sessionStorage.setItem("activeSection", sectionId);
    }

    // Hide Get Started button on Detector page
    const getStartedBtn = document.querySelector(".get-started-btn");

    if (getStartedBtn) {
        getStartedBtn.style.display =
            sectionId === "detector" ? "none" : "inline-block";
    }

    window.scrollTo({
        top: 0,
        behavior: "smooth"
    });
}




// Clear the email text and previous result
function clearEmail() {

    const emailInput = document.getElementById("email_text");

    if (emailInput) {
        emailInput.value = "";

        // Reset the character counter immediately
        emailInput.dispatchEvent(new Event("input"));
    }

    const resultBox = document.querySelector(".result-box");
    const errorBox = document.querySelector(".error-box");

    if (resultBox) {
        resultBox.style.display = "none";
    }

    if (errorBox) {
        errorBox.style.display = "none";
    }
}

// Restore the correct section when the page loads
document.addEventListener("DOMContentLoaded", function() {

    const navigationType = performance.getEntriesByType("navigation")[0]?.type;
    const savedSection = sessionStorage.getItem("activeSection") || "home";
    const activeSection = document.body.dataset.activeSection;

    if (navigationType === "reload") {

        // Clear email input after refreshing
        const emailInput = document.getElementById("email_text");

        if (emailInput) {
            emailInput.value = "";
            emailInput.dispatchEvent(new Event("input"));
        }

        // Keep the current section after refreshing
        showSection(savedSection);

    } else if (activeSection === "detector") {

        // Display the detector after email submission
        showSection("detector");

    } else {

        showSection(savedSection);

    }

});

// Handle View Details button clicks
document.addEventListener("click", function(event) {

    const button = event.target.closest(".view-details-btn");

    if (!button) {
        return;
    }

    const emailId = button.dataset.id;
    const emailText = button.dataset.email;
    const prediction = button.dataset.prediction;
    const date = button.dataset.date;

    viewEmailDetails(emailId, emailText, prediction, date);

});

// Display complete email details in the popup
function viewEmailDetails(emailId, emailText, prediction, date) {

    document.getElementById("detailEmailId").textContent = emailId;

    document.getElementById("detailPrediction").textContent = prediction;

    document.getElementById("detailDate").textContent = date;

    document.getElementById("detailEmailText").textContent = emailText;

    document.getElementById("emailDetailsModal").style.display = "flex";

}


// Close the email details popup
function closeEmailDetails() {

    document.getElementById("emailDetailsModal").style.display = "none";

}

// Update email character counter
document.addEventListener("DOMContentLoaded", function() {

    const emailInput = document.getElementById("email_text");
    const characterCount = document.getElementById("characterCount");

    if (emailInput && characterCount) {

        function updateCharacterCount() {
            const currentLength = emailInput.value.length;

            characterCount.textContent = currentLength;
        }

        emailInput.addEventListener("input", updateCharacterCount);

        // Display the correct count when the page loads
        updateCharacterCount();
    }

});


// Show loading indicator when the email form is submitted
document.addEventListener("DOMContentLoaded", function() {

    const emailForm = document.querySelector(
        '#detector form[action="/predict"]'
    );

    const checkEmailBtn = document.getElementById("checkEmailBtn");
    const buttonText = document.getElementById("buttonText");
    const loadingSpinner = document.getElementById("loadingSpinner");

    if (emailForm && checkEmailBtn && buttonText && loadingSpinner) {

        emailForm.addEventListener("submit", function() {

            if (!emailForm.checkValidity()) {
                return;
            }

            checkEmailBtn.disabled = true;
            buttonText.textContent = "Analysing Email...";
            loadingSpinner.style.display = "inline-block";

        });

    }

});