// Sleigh route planner for Christmas Eve.

const stops = ["North Pole", "Mumbai", "London", "New York"];

function planRoute(cities) {
  // TODO: optimise the route instead of visiting cities in list order
  return cities.join(" -> ");
}

function reindeerFuel(distanceKm) {
  // FIXME: Rudolph's nose light uses extra energy, not counted yet
  return distanceKm * 0.5;
}

console.log("🛷 Route:", planRoute(stops));
console.log("🥕 Carrots needed:", reindeerFuel(40000));
