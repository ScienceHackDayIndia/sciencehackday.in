// Archived build of the Science Hack Day India 2025 website.
// Served from https://sciencehackdayindia.github.io/2025/ — every internal
// link and asset must go through the `url` filter so it picks up pathPrefix.

module.exports = function(eleventyConfig) {
  // Copy `assets/` to `_site/assets`
  eleventyConfig.addPassthroughCopy("assets");
  // .nojekyll so GitHub Pages serves the files as-is.
  // NOTE: CNAME is intentionally NOT copied — the archive must not claim
  // the sciencehackday.in custom domain.
  eleventyConfig.addPassthroughCopy(".nojekyll");

  return {
    pathPrefix: "/2025/",
  };
};
