document.addEventListener('DOMContentLoaded', function () {
  // ১. নিউজলেটার ফর্মের কোড
  const form = document.getElementById('newsletter-form');
  const emailInput = document.getElementById('email');
  const message = document.getElementById('newsletter-message');

  if (form && emailInput && message) {
    form.addEventListener('submit', function (event) {
      event.preventDefault();

      if (!emailInput.value.trim() || !emailInput.checkValidity()) {
        message.textContent = 'Please enter a valid email address.';
        message.className = 'small mt-2 mb-0 text-warning';
        emailInput.focus();
        return;
      }

      message.textContent =
        'Thanks! This demo does not store subscriptions yet.';
      message.className = 'small mt-2 mb-0 text-success';
      form.reset();
    });
  }

  //
  const shareBtn = document.querySelector('.share-toggle-btn');
  const shareMenu = document.querySelector('.share-toggle-menu');

  if (shareBtn && shareMenu) {
    shareBtn.addEventListener('click', function (e) {
      e.preventDefault();
      e.stopPropagation();
      shareMenu.classList.toggle('show');
    });

    document.addEventListener('click', function (e) {
      if (!shareMenu.contains(e.target)) {
        shareMenu.classList.remove('show');
      }
    });
  }
});
