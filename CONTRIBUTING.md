# Contributing

Bug reports and ideas are welcome as issues. Only collaborators can open pull requests.

## Report a problem

[Open an issue](https://github.com/theleetlabs/leet-type/issues) with the text, size, app, operating system and a screenshot. Good things to report: a character that looks broken, boxes that don't join, uneven spacing, or a font that won't install.

## Suggest a change

Open an issue for this too. If you've already found the fix, describe it or paste the lines you'd change.

One person draws these fonts so that they stay consistent, so please don't send new or redrawn letters. If you want your own version, [change the line](README.md#change-a-letter) and build it under a different name.

## For collaborators

Keep each pull request to a single fix, and to a single font if it's about a font. Leave out built files (`.ttf`, `.woff2`, `.zip` and the tester page) unless you're making a release.

Before you open one, build the font you changed and run its test, for example:

```sh
uv run --with-requirements requirements.txt python src/mono/build.py
uv run --with-requirements requirements.txt python src/mono/test.py
```

Then undo the changes to the built files before you commit.

## License

By sending a pull request you agree that your changes are licensed the same way as the files they touch: the [SIL Open Font License 1.1](LICENSE) for the fonts and their letter files, and the [MIT License](MIT.txt) for scripts, stylesheets and documentation.
