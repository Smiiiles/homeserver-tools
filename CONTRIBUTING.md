# Contributing

Thanks for wanting to help. Bug reports, ideas and pull requests are all welcome.

## Reporting a bug

Open an [issue](https://github.com/Smiiiles/homeserver-tools/issues). Describe what you did, what you expected and what happened instead. Also say which script, your distro and include its log output. Leave out paths, IPs, keys or anything else you don't want public.

## Making a change

1. Fork the repo and branch off `main`.
2. Run the script you changed on a test machine, not your real server. Many scripts delete or move files, so use the script's dry-run option if it has one.
3. Run the same checks as CI on the files you changed:

   ~~~
   shellcheck -S error -e SC2148 <script>
   ruff check --select E9,F63,F7,F82 <script.py>
   ~~~

4. If users will notice the change, add a line under `[Unreleased]` in [CHANGELOG.md](CHANGELOG.md).
5. Open a pull request that says what changed and how you tested it.

Open an issue first for bigger changes or new features, so we can agree on the approach before you spend time on it.

## Be careful with

These scripts run on real servers, often as root:

- anything that deletes files, torrents or media
- firewall, VPN and network changes, which can cut off the server or leak your IP
- tokens and API keys. Never commit them

Say in the pull request if your change touches any of these, and why.

## License

By contributing, you agree that your contributions are licensed under the MIT License, the same as the rest of the project.

If you contribute code or text you didn't write, say where it's from and make sure its license allows it.
