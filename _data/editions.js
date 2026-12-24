// Previous Science Hack Day India websites. Each edition is a separate,
// archived repository under github.com/ScienceHackDayIndia, served from
// sciencehackdayindia.github.io/<year>/.
//
// 2025: the archive repository is prepared but NOT yet published. Its link
// will 404 until ScienceHackDayIndia/2025 is created and Pages is enabled —
// publish the archive before deploying this site.
const base = "https://sciencehackdayindia.github.io";
module.exports = [2025, 2024, 2023, 2022, 2019, 2018, 2017, 2016].map((year) => ({
  year,
  url: `${base}/${year}/`,
  repo: `https://github.com/ScienceHackDayIndia/${year}`,
}));
