# Contributing

Bug reports and small fixes are welcome.

## Report a problem

[Open an issue](https://github.com/theleetlabs/leet-type/issues) with the text, size, app, operating system and a screenshot. Good things to report: a character that looks broken, boxes that don't join, uneven spacing, or a font that won't install.

## Send a fix

Pull requests are for small fixes to the build scripts, stylesheets, checks and docs. Keep each one to a single fix, and to a single font if it's about a font.

**Please don't send new or redrawn letters.** One person draws these fonts so that they stay consistent. If a letter bothers you, open an issue with a screenshot. If you want your own version, [change the line](README.md#change-a-letter) and build it under a different name.

**Don't include built files.** Leave out `.ttf`, `.woff2`, `.zip` and the tester page. Nobody can review a font file by reading it, so the maintainer builds them from source. A check rejects pull requests from forks that contain them.

## Before you open a pull request

Build the font you changed and run its test, for example:

```sh
uv run --with-requirements requirements.txt python src/mono/build.py
uv run --with-requirements requirements.txt python src/mono/test.py
```

Then undo the changes to the built files before you commit.

## License

By sending a pull request you agree that your changes are licensed the same way as the files they touch: the [SIL Open Font License 1.1](LICENSE) for the fonts and their letter files, and the [MIT License](MIT.txt) for scripts, stylesheets and documentation.
