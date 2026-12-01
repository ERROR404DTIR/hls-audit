# HLS Audit

Catch common HLS manifest mistakes before publishing a stream.

<p align="center"><img src="assets/banner.svg" alt="HLS Audit animated banner" width="100%"></p>

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Runtime](https://img.shields.io/badge/Runtime-stdlib-16A34A) ![License](https://img.shields.io/badge/License-MIT-8B5CF6)

## Why it exists

A small playlist typo can break playback across devices. HLS Audit checks manifest text without downloading media segments or contacting a streaming server.

## Features

- Checks the EXTM3U header and media target duration.
- Pairs EXTINF entries with segment URI lines.
- Compares rounded segment durations with the target duration.
- Reports media/master playlist type and end-list state.

## Run

```bash
python3 main.py live.m3u8
python3 main.py master.m3u8 --json
python3 -m unittest discover -s tests -v
```

## Limitations

This is a focused structural checker based on common RFC 8216 rules. It does not fetch segments, validate codecs, decrypt media or fully validate every playlist extension.

## License

MIT. See [LICENSE](LICENSE).

More tools: [error404dt.ir](https://error404dt.ir).
