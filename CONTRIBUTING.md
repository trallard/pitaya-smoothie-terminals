<div align="center">
  <img alt="Logo" src="https://github.com/trallard/pitaya_smoothie/blob/main/images/logos/wording_full.svg?raw=true" width="250" />
</div>
<br>
<br>

## Contribution guidelines

- [Contribution guidelines](#contribution-guidelines)
- [Share your thoughts, bugs, requests and the such](#share-your-thoughts-bugs-requests-and-the-such)
  - [Issue labels](#issue-labels)
- [Make a change](#make-a-change)
  - [Change the colours](#change-the-colours)
  - [Update the screenshots](#update-the-screenshots)
  - [Release a new version](#release-a-new-version)
- [Thank you!](#thank-you)

Welcome to this project and thanks for thinking about contributing to it 🙏🏼.

To get started, you will need a [GitHub account](https://github.com/) and sign-in.

You'll use [Markdown](https://daringfireball.net/projects/markdown) to chat in issues and pull requests on GitHub. You can think of Markdown as a few little symbols around your text that will allow GitHub to render the text with formatting. For example, you could write words as bold (**bold**), or in italics (*italics*), or as a link ([link](https://https://youtu.be/dQw4w9WgXcQ)) to another webpage.

GitHub has a helpful page on [getting started with writing and formatting Markdown on GitHub](https://help.github.com/articles/getting-started-with-writing-and-formatting-on-github)

## Share your thoughts, bugs, requests and the such

Issues are individual pieces of work that need to be completed to move the project forward. A general guideline: if you find yourself tempted to write a great big issue that is difficult to describe as one unit of work, please consider splitting it into two or more issues.

Issues are assigned [labels][labels] which explain how they relate to the overall project's goals and immediate next steps.

### Issue labels

The current list of labels are [in our GitHub repository][labels] and include:

* ![Question](https://img.shields.io/badge/-question%20❔-d876e3.svg) These issues are questions and represent a great place to start. Whoever has opened the issue wants to hear from you!

 To reply, read the question and then respond in a variety of different ways:

 * If you want to agree with everything you can react to the post with one of :+1: :rocket: :heart: :tada:
 * Alternatively you could write a comment to:
   * express your emotions more dramatically
   * provide a more nuanced description of your answer (using your words)
   * ask for a clarification
   * ask a follow-up question

<br>

* ![No Code ⚡️](https://img.shields.io/badge/-no%20code%20⚡️-602080.svg) These issues don't require any coding knowledge.

 If you're looking to contribute but aren't very confident in your coding skills, these issues are a great place to start.

 All issues with the `no code :lightning:` label are asking for feedback or suggestions.

<br>

* ![Good First Issue](https://img.shields.io/badge/-good%20first%20issue-7057ff.svg) These issues contain a task that anyone with any level of experience can help.

 We can not encourage you enough to submit even the tiniest change to the project repository. Let's go from :confused: & :anguished: to :smiley: & :tada: together!

<br>

* ![Help Wanted 🙌🏼](https://img.shields.io/badge/-help%20wanted%20🙌-01d28e.svg) These issues contain a task that a member of the team has determined we need additional help with.

 If you have particular skills, then consider reading through these issues as they are a great place to offer your expertise.

 If you aren't sure what to offer, you could also recommend issues to your friends/colleagues who may be able to help.

<br>

* ![Bugs 🐛](https://img.shields.io/badge/-bug%20🐛-eb4d4b.svg) These issues point to problems in the project.

 If you find a bug, please give as much detail as possible in your issue.

 If you experience the same bug as one already listed, please add any additional information that you have as a comment.

<br>

* ![Enhancement ✨](https://img.shields.io/badge/-enhancement%20✨-9B90C8.svg) These issues are asking for enhancements to be added to the project.

Please try to make sure that your enhancement is distinct from any others that have already been requested or implemented. If you find one that's similar, but there are subtle differences, please reference the other request in your issue.

<br>

* ![Documentation 📖](https://img.shields.io/badge/-documentation%20📖-ffb5b5.svg) These issues are asking for enhancements or improvement to the documentation.

<br>

## Make a change

Once you've identified one of the issues above that you feel you can contribute to, you're ready to make a change to the project repository! :tada::smiley:

1. First, describe what you're planning to do as a comment on the issue, (and this might mean making a new issue).

   [This blog][link_pushpullblog] is an excellent explanation of why putting this work in upfront is so useful to everyone involved.

2. [Fork][link_fork] the [Pitaya Smoothie repo][link_repo] to your profile.

   You can now do whatever you want with this copy of the project. You won't mess up anyone else's work, so you're super safe.

3. Make the changes you've discussed.

   Try to keep the changes focused rather than changing lots of things at once. If you feel tempted to branch out then please *literally* branch out: create [separate branches][link_branches] for different updates to make the next step much more manageable!

4. Submit a [pull request][link_pullrequest].
   The maintainer will review your changes, have a bit of discussion and hopefully merge them in!

**Success!!** :tada: Well done! And thank you :smiley::tada::sparkles:

### Change the colours

Do not edit the theme files by hand.
The colours come from the [main Pitaya Smoothie repository][main_repo],
and `scripts/build_terminal_themes.py` turns them into a theme for each terminal:

| Folder              | Terminal         | Format                             |
|---------------------|------------------|------------------------------------|
| `iterm2/`           | iTerm2           | `.itermcolors` (XML property list) |
| `ghostty/`          | Ghostty          | Ghostty config, no extension       |
| `warp/`             | Warp             | `.yaml`                            |
| `windows-terminal/` | Windows Terminal | `.json` colour scheme              |
| `alacritty/`        | Alacritty        | `.toml`                            |

To change a colour:

1. Change it in `src/palette.json` in the [main repository][main_repo] and run its build,
   which writes `palette.generated.json`.
   Open the pull request for the colour change there, so that every Pitaya Smoothie theme stays in sync.
2. Copy that `palette.generated.json` to `palette/` in this repository, then
   rebuild the terminal themes with Python 3 (the script only uses the standard library):

   ```bash
   python scripts/build_terminal_themes.py
   ```

3. Commit the theme files together with the pinned palette, and the script if you changed it.
   CI fails if the committed themes don't match the pinned palette.
   Then [update the screenshots](#update-the-screenshots) so the README shows the new colours.
4. Add your change to the section for the next version in [`CHANGELOG.md`](./CHANGELOG.md),
   or start that section if there isn't one yet.

To change where a colour goes in one terminal, for example the Warp accent,
edit the function for that terminal in `scripts/build_terminal_themes.py` and rebuild.
To add a terminal, add a function that returns the file's contents and
add its folder, extension and function to the list in `main()`.
Then add installation steps to the [README](./README.md).

### Update the screenshots

The screenshots in the README are taken with [VHS](https://github.com/charmbracelet/vhs),
which runs a terminal in the background and saves what it shows as an image.
Update them when the colours change, or when you change what they show.

1. [Install VHS](https://github.com/charmbracelet/vhs#installation), for example with `brew install vhs`.
2. Take a screenshot of every theme:

   ```bash
   python scripts/take_screenshots.py
   ```

   To take only some, pass their file names, for example
   `python scripts/take_screenshots.py pitaya-neon pitaya-neon-spring`.

3. Check the images in `assets/screenshots/` and commit them.

How it works:

- `scripts/screenshots/demo.sh` prints the sample in the screenshots: fake `git status`,
  `ls` and `pytest` output, then every ANSI colour as text and as a background.
  The output is fixed text, so it looks the same on every machine.
  Edit this script to change what the screenshots show.
- `scripts/take_screenshots.py` reads the colours of each theme from the pinned palette
  and writes a VHS tape for it in a temporary folder.
  The tape sets the terminal size, font size and theme, runs `demo.sh`
  and saves the screenshot to `assets/screenshots/<file name>.png`.
  Edit the `TAPE` template in this script to change the size or the font.

Running the script again with the same palette gives the same images,
so `git diff` only shows a change when the colours or the sample changed.
This was checked on macOS with VHS 2.0.1: other systems or versions of VHS may render text slightly differently.

### Release a new version

Releases follow [Semantic Versioning](https://semver.org/), as described in the [changelog](./CHANGELOG.md).

1. Check that the new version's section in [`CHANGELOG.md`](./CHANGELOG.md) is complete, and add today's date to its heading.
2. Merge to `main`, then tag the release and push the tag:

   ```sh
   git tag -a v2.0.0 -m "v2.0.0"
   git push origin v2.0.0
   ```

The [release workflow](./.github/workflows/release.yml) checks the themes, packages them
with `scripts/package_release.py`, and publishes the GitHub release with the notes from the changelog.

## Thank you!

You are awesome. :purple_heart::sparkles::star:

And if you've found typos in this (or any other) page, you could consider submitting your very first pull request to fix them.

[link_pushpullblog]: https://www.igvita.com/2011/12/19/dont-push-your-pull-requests/
[link_fork]: https://help.github.com/articles/fork-a-repo/
[link_branches]: https://help.github.com/articles/creating-and-deleting-branches-within-your-repository/
[link_pullrequest]: https://help.github.com/articles/proposing-changes-to-a-project-with-pull-requests/
[labels]: https://github.com/trallard/pitaya-smoothie-terminals/labels
[repository]: https://github.com/trallard/pitaya-smoothie-terminals
[main_repo]: https://github.com/trallard/pitaya_smoothie
[issues]: https://github.com/trallard/pitaya-smoothie-terminals/issues
[link_repo]: https://github.com/trallard/pitaya-smoothie-terminals
