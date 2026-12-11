(function () {
  var FORM_ENDPOINT = "https://formsubmit.co/ajax/nrichie@vrtg.io";

  var toggle = document.querySelector("[data-nav-toggle]");
  var nav = document.querySelector("#site-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      document.body.classList.toggle("nav-open", open);
    });
    function closeNav() {
      nav.classList.remove("is-open");
      toggle.setAttribute("aria-expanded", "false");
      document.body.classList.remove("nav-open");
    }
    nav.querySelectorAll("a, [data-nav-close]").forEach(function (link) {
      link.addEventListener("click", closeNav);
    });
  }

  document.querySelectorAll("form[data-quote-form]").forEach(function (form) {
    form.addEventListener("submit", function (event) {
      event.preventDefault();
      if (!form.checkValidity()) {
        form.reportValidity();
        return;
      }
      var status = form.querySelector("[data-form-status]");
      var button = form.querySelector('[type="submit"]');
      if (button) button.disabled = true;
      if (status) {
        status.hidden = true;
        status.classList.remove("is-error");
        status.textContent = "";
      }
      var data = {};
      new FormData(form).forEach(function (value, key) {
        data[key] = value;
      });
      fetch(FORM_ENDPOINT, {
        method: "POST",
        headers: {
          Accept: "application/json",
          "Content-Type": "application/json"
        },
        body: JSON.stringify(data)
      })
        .then(function (response) {
          if (!response.ok) throw new Error("request failed");
          return response.json().catch(function () {
            return {};
          });
        })
        .then(function (payload) {
          if (payload && (payload.success === false || payload.success === "false")) {
            throw new Error("rejected");
          }
          form.innerHTML = "<h2>Thanks, we'll be in touch within one business day</h2>";
        })
        .catch(function () {
          if (button) button.disabled = false;
          if (status) {
            status.hidden = false;
            status.classList.add("is-error");
            status.innerHTML = 'We couldn\'t send that just now. Please call <a href="tel:+19412165238">(941) 216-5238</a> and we\'ll take it from there.';
          }
        });
    });
  });
})();
