(function () {
  var KEY = "aci-consent";
  var banner = document.getElementById("cookie-banner");
  var accept = document.getElementById("cookie-accept");
  var reject = document.getElementById("cookie-reject");
  var settings = document.getElementById("cookie-settings");
  if (!banner) return;

  function stored() {
    try { return localStorage.getItem(KEY); } catch (e) { return null; }
  }

  function apply(choice) {
    try { localStorage.setItem(KEY, choice); } catch (e) {}
    banner.hidden = true;
    // Advertising and analytics scripts are only allowed here.
    // Nothing loads on "rejected"; the AdSense GDPR message handles ad consent once approved.
    if (choice === "accepted" && typeof window.__aciLoadAds === "function") {
      window.__aciLoadAds();
    }
  }

  if (!stored()) banner.hidden = false;
  if (accept) accept.addEventListener("click", function () { apply("accepted"); });
  if (reject) reject.addEventListener("click", function () { apply("rejected"); });
  if (settings) settings.addEventListener("click", function (e) {
    e.preventDefault();
    banner.hidden = false;
  });
})();
