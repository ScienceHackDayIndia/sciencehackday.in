// Science Hack Day India 2026 — https://sciencehackday.in
// Output directory: _site (deployed to gh-pages by .github/workflows).

module.exports = function (eleventyConfig) {
  eleventyConfig.addPassthroughCopy("assets");
  eleventyConfig.addPassthroughCopy("CNAME");

  // Source material and tooling that must not end up on the site.
  eleventyConfig.ignores.add("SHD 2026 artwork/**");
  eleventyConfig.ignores.add("tools/**");
  eleventyConfig.ignores.add("lib/**");
  eleventyConfig.ignores.add("README.md");

  // Absolute URL for canonical / Open Graph tags.
  eleventyConfig.addFilter("absolute", (path, base) => new URL(path, base).href);
};
