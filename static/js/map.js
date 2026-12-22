(function (global) {
  "use strict";

  function escapeHtml(value) {
    return String(value == null ? "" : value).replace(/[&<>"']/g, function (character) {
      return {
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
      }[character];
    });
  }

  function makeMarkerIcon(kind, label) {
    return global.L.divIcon({
      className: "",
      html: '<span class="route-marker ' + kind + '">' + escapeHtml(label) + "</span>",
      iconSize: [34, 34],
      iconAnchor: [17, 17],
      popupAnchor: [0, -18]
    });
  }

  function validLocation(location) {
    return location &&
      Number.isFinite(Number(location.latitude)) &&
      Number.isFinite(Number(location.longitude));
  }

  function addStopMarker(map, location, kind, label, title, detail) {
    const marker = global.L.marker(
      [Number(location.latitude), Number(location.longitude)],
      { icon: makeMarkerIcon(kind, label) }
    ).addTo(map);

    const popupTitle = escapeHtml(title || location.name || "Route stop");
    const popupDetail = detail ? "<br>" + escapeHtml(detail) : "";
    marker.bindPopup("<strong>" + popupTitle + "</strong>" + popupDetail);
    return marker;
  }

  global.initFoodBridgeMap = function (elementId, route) {
    const container = document.getElementById(elementId);
    if (!container) return;

    if (!global.L || !global.L.map) {
      container.classList.add("map-unavailable");
      container.textContent = "The interactive map is unavailable right now. Please check your connection and reload.";
      return;
    }

    if (!route || !validLocation(route.start_location) || !validLocation(route.ngo_location)) {
      container.classList.add("map-unavailable");
      container.textContent = "Route preview is unavailable because location data is incomplete.";
      return;
    }

    const map = global.L.map(container, {
      scrollWheelZoom: false,
      zoomControl: true
    });

    global.L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
      maxZoom: 19,
      attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
    }).addTo(map);

    const start = route.start_location;
    const destination = route.ngo_location;
    const stops = Array.isArray(route.ordered_stops)
      ? route.ordered_stops.filter(validLocation)
      : [];
    const points = [[Number(start.latitude), Number(start.longitude)]];

    addStopMarker(map, start, "start", "S", start.name || "Campus staging point", "Route start");

    stops.forEach(function (stop, index) {
      const sequence = Number.isFinite(Number(stop.stop_sequence))
        ? Number(stop.stop_sequence)
        : index + 1;
      const mealDetail = stop.meal_quantity == null
        ? "Pickup " + sequence
        : Number(stop.meal_quantity) + " meals · pickup " + sequence;

      addStopMarker(map, stop, "", sequence, stop.name, mealDetail);
      points.push([Number(stop.latitude), Number(stop.longitude)]);
    });

    addStopMarker(map, destination, "finish", "NGO", destination.name, destination.address);
    points.push([Number(destination.latitude), Number(destination.longitude)]);

    global.L.polyline(points, {
      color: "#26815d",
      weight: 4,
      opacity: 0.82,
      dashArray: "8 8",
      lineCap: "round"
    }).addTo(map);

    map.fitBounds(points, { padding: [36, 36], maxZoom: 15 });
    global.setTimeout(function () {
      map.invalidateSize();
    }, 0);
  };
})(window);
