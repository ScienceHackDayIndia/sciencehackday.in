// Primes below 200, used as a typographic motif.
module.exports = Array.from({ length: 199 }, (_, i) => i + 2).filter((n) => {
  for (let d = 2; d * d <= n; d++) if (n % d === 0) return false;
  return true;
});
