// Joins the schedule with talks and the panel, and formats times, so that
// templates never hard-code a time. Edit schedule.js / talks.js / panel.js,
// not this file.
const schedule = require("./schedule.js");
const talks = require("./talks.js");
const panel = require("./panel.js");
const { range } = require("../lib/time.js");

const items = [];
for (const raw of schedule.items) {
  const item = { ...raw, time: range(raw.start, raw.end) };
  if (item.kind === "talk") {
    const talk = talks[item.talk];
    if (!talk) throw new Error(`schedule.js: unknown talk id "${item.talk}"`);
    item.title = talk.title;
    item.speaker = talk.speaker;
  } else if (item.kind === "panel") {
    item.title = `Panel Discussion: ${panel.title}`;
    item.subtitle = panel.subtitle;
  }
  if (item.kind === "break") {
    // A short break is shown attached to the talk immediately before it.
    const prev = items[items.length - 1];
    if (!prev || prev.kind !== "talk") throw new Error("schedule.js: a break must follow a talk");
    prev.followedBy = { title: item.title, time: item.time };
    continue;
  }
  items.push(item);
}

const find = (kind) => items.find((i) => i.kind === kind);
const talkSlots = items.filter((i) => i.kind === "talk");

module.exports = {
  timezone: schedule.timezone,
  note: schedule.note,
  items,
  // Talks in programme order, with their slot.
  talks: talkSlots.map((slot) => ({ id: slot.talk, ...talks[slot.talk], time: slot.time, followedBy: slot.followedBy })),
  panelTime: find("panel").time,
  demo: find("demo"),
};
