// "16:45" -> "4:45 PM". Schedule data is written in 24-hour IST.
function clock(hhmm) {
  const [h, m] = hhmm.split(":").map(Number);
  const suffix = h >= 12 ? "PM" : "AM";
  return `${((h + 11) % 12) + 1}:${String(m).padStart(2, "0")} ${suffix}`;
}
const range = (start, end) => `${clock(start)} – ${clock(end)}`;
module.exports = { clock, range };
