(function () {
  var DURATION = 750;

  function animateOpen(el) {
    el.style.overflow = "hidden";
    el.style.height = "0px";
    el.style.opacity = "0";
    el.offsetHeight;
    var target = el.scrollHeight;
    el.style.transition = "height " + DURATION + "ms cubic-bezier(.22,1,.36,1), opacity " + DURATION + "ms ease";
    el.style.height = target + "px";
    el.style.opacity = "1";
    window.setTimeout(function () {
      el.style.height = "auto";
      el.style.overflow = "";
    }, DURATION + 20);
  }

  function animateClose(el, done) {
    el.style.overflow = "hidden";
    el.style.height = el.scrollHeight + "px";
    el.offsetHeight;
    el.style.transition = "height " + DURATION + "ms cubic-bezier(.22,1,.36,1), opacity " + DURATION + "ms ease";
    el.style.height = "0px";
    el.style.opacity = "0";
    window.setTimeout(function () {
      if (done) done();
    }, DURATION + 20);
  }

  function enhanceFaq(root) {
    root.querySelectorAll(".svc-faq details").forEach(function (d) {
      var body = d.querySelector(".svc-faq__body");
      if (!body) return;

      if (d.open) {
        body.style.height = "auto";
        body.style.opacity = "1";
        body.style.overflow = "";
      } else {
        body.style.height = "0px";
        body.style.opacity = "0";
        body.style.overflow = "hidden";
      }

      d.addEventListener("click", function (e) {
        var summary = d.querySelector("summary");
        if (!summary || !summary.contains(e.target) && e.target !== summary) return;
        e.preventDefault();

        if (d.open) {
          animateClose(body, function () {
            d.removeAttribute("open");
          });
        } else {
          // close siblings slowly (accordion)
          root.querySelectorAll(".svc-faq details[open]").forEach(function (other) {
            if (other === d) return;
            var ob = other.querySelector(".svc-faq__body");
            if (!ob) {
              other.removeAttribute("open");
              return;
            }
            animateClose(ob, function () {
              other.removeAttribute("open");
            });
          });
          d.setAttribute("open", "");
          animateOpen(body);
        }
      });
    });
  }

  function onReady() {
    document.querySelectorAll(".svc-page").forEach(enhanceFaq);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", onReady);
  } else {
    onReady();
  }
})();
