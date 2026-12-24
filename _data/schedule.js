// Programme for Saturday, 26 December 2026.
// Only times confirmed by the organisers are filled in; everything else is
// null and renders as "Time to be announced". The five talks are listed from
// _data/talks.js by the schedule page, so they are not repeated here.
module.exports = {
  note: "Detailed timings for the talks and meals will be published closer to the day.",
  items: [
    { time: "9:00 AM", title: "Day begins", kind: "milestone" },
    { time: null, title: "Breakfast", kind: "meal" },
    { time: null, title: "Invited talks", kind: "talks" },
    { time: null, title: "Lunch", kind: "meal" },
    { time: null, title: "High tea", kind: "meal" },
    { time: "5:00 PM", end: "6:00 PM", title: "Panel discussion: Where the Hell Are We Going?!", kind: "panel" },
    { time: "6:00 PM", title: "Close", kind: "milestone" },
  ],
};
