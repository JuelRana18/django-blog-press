// The Daily Chronicle — small front-end interactions
// Demo only: connect a mailing-list service to store subscriptions.

document.addEventListener("DOMContentLoaded", function () {
  const form = document.getElementById("newsletter-form");
  const emailInput = document.getElementById("email");
  const message = document.getElementById("newsletter-message");

  if (!form || !emailInput || !message) return;

  form.addEventListener("submit", function (event) {
    event.preventDefault();

    if (!emailInput.value.trim() || !emailInput.checkValidity()) {
      message.textContent = "Please enter a valid email address.";
      message.className = "small mt-2 mb-0 text-warning";
      emailInput.focus();
      return;
    }

    message.textContent = "Thanks! This demo does not store subscriptions yet.";
    message.className = "small mt-2 mb-0 text-success";
    form.reset();
  });
});
