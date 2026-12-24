// Pages that existed on sciencehackday.in in 2025 but not in 2026.
// Each gets a small redirect page so old links keep working: they now point
// at the same page in the 2025 archive.
const archive = "https://sciencehackdayindia.github.io/2025";
module.exports = [
  { from: "/partners/", to: `${archive}/partners/` },
  { from: "/projects/", to: `${archive}/projects/` },
  { from: "/workshop/", to: `${archive}/workshop/` },
  { from: "/writeups/harmonicoscillator/", to: `${archive}/writeups/harmonicoscillator/` },
  { from: "/writeups/soldering/", to: `${archive}/writeups/soldering/` },
];
