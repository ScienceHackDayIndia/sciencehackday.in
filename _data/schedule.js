// Finalised programme for Saturday, 26 December 2026. All times IST, 24-hour.
// This file is the single source of truth for times: talk and panel times
// shown elsewhere are derived from it in _data/programme.js.
//
// kind: "meal" | "milestone" | "talk" (talk: id in _data/talks.js)
//       | "break" (shown attached to the talk before it) | "demo" | "panel"
module.exports = {
  timezone: "IST",
  note: "Programme is subject to minor changes.",
  items: [
    { start: "09:00", end: "10:00", kind: "meal", title: "Breakfast & Registration" },
    { start: "10:00", end: "10:05", kind: "milestone", title: "Introduction & Welcome" },
    { start: "10:15", end: "11:00", kind: "talk", talk: "bamboo" },
    { start: "11:00", end: "11:15", kind: "break", title: "Break" },
    { start: "11:15", end: "12:00", kind: "talk", talk: "shelter" },
    { start: "12:00", end: "12:15", kind: "break", title: "Break" },
    { start: "12:15", end: "13:00", kind: "talk", talk: "hardware" },
    { start: "13:00", end: "14:00", kind: "meal", title: "Lunch & Networking" },
    { start: "14:00", end: "14:45", kind: "talk", talk: "unbroken" },
    { start: "14:45", end: "15:00", kind: "break", title: "Break" },
    { start: "15:00", end: "15:45", kind: "talk", talk: "stars" },
    { start: "15:45", end: "16:00", kind: "break", title: "Break" },
    {
      start: "16:00", end: "16:45", kind: "demo",
      title: "High Tea & Demo Lab Visit",
      description: "Explore scientific demonstrations, interactive exhibits and hands-on experiments at Makerspace Belgaum.",
      link: "/speakers/#demos",
    },
    { start: "16:45", end: "17:45", kind: "panel" },
    { start: "17:45", end: "18:00", kind: "milestone", title: "Closing Remarks" },
  ],
};
