# CMSDAS 2027 TTGamma Long Exercise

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
schedule, episode navigation, internal links, anchors and local assets.
The site build needs no CMS software. Running the exercises needs the
LPC environments described on the setup and fitting pages.

## Maintain the lesson

- Edit `index.md`, `setup.md`, `reference.md` and `_extras/guide.md` directly.
- The numbered files in `_episodes/` define the order, timing estimates,
  questions, objectives and key points. The home page, navigation,
  reference and combined view read the same collection.
- Set the student branch, container image and event URL in `_config.yml`.
  Shared notebook and script links live in `_includes/links.md`.
- Before changing editions, check the EOS paths, channel and histogram
  names, and the reference output against the actual student branch.
  The three PNGs in `fig/` are saved notebook outputs from
  `TTGammaCoffeaExercises.ipynb` and `TTGammaProcessorDevelopment.ipynb`.
- Use the instructor checklist before announcing a new edition.
  The student workflow is based on `students2026` at `f8bc7d1` and the
  supplied TTGamma TWiki text. No TWiki access is required for the lesson.

## Publish with GitHub Pages

After review, push this branch to `FNALLPC/TTGamma_LongExercise`.
In **Settings → Pages**, choose **Deploy from a branch**, `gh-pages`,
`/ (root)`. Check the Pages deployment in **Actions**. The expected
project URL is `https://fnallpc.github.io/TTGamma_LongExercise/`.
Keep the analysis branch as the repository default.

## Attribution

The layouts, includes and front-end assets adapt the Carpentries 9.5.3
template from [MuonDAS at cac688b](https://github.com/FNALLPC/MuonDAS/tree/cac688bad083419ad97f32bc8017ef877406da94).
See [the template licenses](LICENSE.md). The schedule, navigation and
lesson content have been adapted for TTGamma. The instructor guide credits
the original exercise authors and facilitators.
