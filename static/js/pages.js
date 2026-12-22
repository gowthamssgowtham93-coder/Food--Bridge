(function () {
  "use strict";

  const portalContent = {
    donor: {
      icon: "🍞",
      name: "Food donor",
      title: "Give good food a next stop.",
      description: "A sample donor view for sharing surplus portions and pickup details with nearby community partners.",
      intro: "Food providers can make surplus visible with the details a coordinator needs to arrange a timely pickup.",
      metricOne: "12",
      metricOneLabel: "Example portions ready to share",
      metricTwo: "2",
      metricTwoLabel: "Sample nearby collection plans",
      metricThree: "6:30 PM",
      metricThreeLabel: "Illustrative pickup window",
      panelTitle: "Post a surplus offer",
      panelText: "A connected donor workspace could list portion counts, preparation times, pickup deadlines, and collection status."
    },
    ngo: {
      icon: "🏢",
      name: "Community kitchen",
      title: "Bring nearby donations together.",
      description: "A sample kitchen view for matching community meal needs with nearby offers and coordinated pickups.",
      intro: "Receiving organizations can plan around meal requirements and review a combined collection before the handoff.",
      metricOne: "80",
      metricOneLabel: "Example meal target",
      metricTwo: "5",
      metricTwoLabel: "Illustrative pickup stops",
      metricThree: "6.4 km",
      metricThreeLabel: "Example coordinated route",
      panelTitle: "Build a collection plan",
      panelText: "A connected kitchen workspace could group suitable nearby donations, organize a route, and confirm receipt."
    },
    volunteer: {
      icon: "🚴",
      name: "Volunteer driver",
      title: "Make every pickup count.",
      description: "A sample volunteer view for following an ordered collection circuit and confirming each food handoff.",
      intro: "Volunteer drivers can see which stops come next and help keep a multi-donor pickup organized.",
      metricOne: "5",
      metricOneLabel: "Example route stops",
      metricTwo: "1",
      metricTwoLabel: "Coordinated collection circuit",
      metricThree: "80+",
      metricThreeLabel: "Illustrative meals on the route",
      panelTitle: "Follow the pickup sequence",
      panelText: "A connected driver workspace could list stop order, pickup details, and delivery confirmation steps."
    }
  };

  function initializePortalPreview() {
    const title = document.getElementById("portalTitle");
    if (!title) return;

    const role = new URLSearchParams(window.location.search).get("role");
    const content = portalContent[role] || portalContent.donor;
    document.title = content.name + " Preview | FoodBridge";

    const values = {
      portalTitle: content.title,
      portalDescription: content.description,
      roleIcon: content.icon,
      roleName: content.name,
      portalIntro: content.intro,
      metricOne: content.metricOne,
      metricOneLabel: content.metricOneLabel,
      metricTwo: content.metricTwo,
      metricTwoLabel: content.metricTwoLabel,
      metricThree: content.metricThree,
      metricThreeLabel: content.metricThreeLabel,
      panelTitle: content.panelTitle,
      panelText: content.panelText
    };

    Object.keys(values).forEach(function (id) {
      const element = document.getElementById(id);
      if (element) element.textContent = values[id];
    });
  }

  function initializeInterestForm() {
    const form = document.getElementById("interestForm");
    const message = document.getElementById("formMessage");
    const roleSelect = document.getElementById("role");
    if (!form || !message) return;

    const requestedRole = new URLSearchParams(window.location.search).get("role");
    if (roleSelect && ["donor", "ngo", "volunteer"].includes(requestedRole)) {
      roleSelect.value = requestedRole;
    }

    form.addEventListener("submit", function (event) {
      event.preventDefault();
      if (!form.reportValidity()) return;

      const name = new FormData(form).get("name");
      message.textContent = "Thanks, " + name + ". This demo form is not connected to a service, so your interest has not been sent or saved.";
      message.classList.add("is-visible");
    });
  }

  initializePortalPreview();
  initializeInterestForm();
})();
