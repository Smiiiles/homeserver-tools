# Contributing

Thanks for wanting to help. Bug reports, ideas and pull requests are all welcome.

## Reporting a bug

Open an [issue](https://github.com/Smiiiles/homeserver-tools/issues). Describe what you did, what you expected and what happened instead. Also say which script, your distro and include its log output. Leave out paths, IPs, keys or anything else you don't want public.

## Making a change

1. Fork the repo and branch off `main`.
2. Make your change in the existing code style. Look at the surrounding code first so it fits in.
3. Run the script you changed on a test machine or with a dry run if it has one. Check `bash -n` on shell scripts.
4. Open a pull request that says what changed and how you tested it.

For larger changes or new features, open an issue first, so the idea and approach can be discussed before you spend time on it.

## Review

Every pull request is reviewed before merging. Changes get extra attention when they touch:

- anything that deletes files, torrents or media
- anything run as root or touching the firewall, VPN or network
- secrets, tokens and API keys, which must never be committed
- paths and ports that only fit one server

If your change touches any of these, say so in the pull request and explain why it's needed.

## License

By contributing, you agree that your contributions are licensed under the MIT License, the same as the rest of the project.

If you contribute code or text you didn't write, say where it's from and make sure its license allows it.
