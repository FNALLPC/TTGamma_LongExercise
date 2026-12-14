# TTGamma Long Exercise

This is the Carpentries lesson for the TTGamma cross-section measurement.
The `gh-pages` branch contains the website. The [student
branch](https://github.com/FNALLPC/TTGamma_LongExercise/tree/students2026)
contains the analysis and notebooks. Keep the two checkouts separate.

## Preview and check

From the root of the website checkout, with Ruby 3.2 or 3.3 and Bundler installed, run

~~~bash
bundle install
bundle exec jekyll serve --baseurl ""
~~~

Open [the local site](http://127.0.0.1:4000/). To check the production
project path, run the following from this checkout.

~~~bash
bundle exec jekyll build --baseurl /TTGamma_LongExercise
python3 bin/check_site.py _site /TTGamma_LongExercise
~~~

The link checker uses the Python standard library. It checks the rendered
contents list, episode navigation, internal links, anchors and local assets.
It also compares the full exercise with the individual pages.
The site build needs no CMS software. Running the exercises needs the
LPC environments described on the setup and fitting pages.

## Maintain the lesson

The lesson follows the supplied LPC TTgamma TWiki, including the original
facilitators, commands and dated signatures. Students use `students2026`.
The [facilitator branch](https://github.com/FNALLPC/TTGamma_LongExercise/tree/facilitators2026)
contains the completed `ttgamma/processor.py` for instructor reference.
Check the instructions against the teaching branch and the LPC environment before class.

The original NanoAOD workbook, TopSystematics and LumiRecommendationsRun2
references were background reading. The lesson uses its own sample example,
systematics table and 2016 luminosity uncertainty.

- Edit the introduction in `index.md`, the reading list in `reference.md`
  and the setup and data sections in `setup.md`.
- Edit the nine numbered Markdown files under `_episodes/` for the exercises.
  Keep the filenames stable to preserve the episode URLs.
- The contents list and the full exercise view use these same sources.
  The branch in `_config.yml` controls the student code link in the navigation.

## Publish with GitHub Pages

After review, push this branch to `FNALLPC/TTGamma_LongExercise`.
In **Settings → Pages**, choose **Deploy from a branch**, `gh-pages`,
`/ (root)`. Check the Pages deployment in **Actions**. The expected
project URL is `https://fnallpc.github.io/TTGamma_LongExercise/`.
Keep the analysis branch as the repository default.

## Attribution

The layouts, includes and front-end assets adapt the Carpentries 9.5.3
template from [MuonDAS at cac688b](https://github.com/FNALLPC/MuonDAS/tree/cac688bad083419ad97f32bc8017ef877406da94).
See [the template licenses](LICENSE.md). The home page lists the
original facilitators. The final episode retains both TWiki signatures.
