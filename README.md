# Sum up 29 November's world news in one image

Entry for the make.fun bounty
[Sum up 29 November's world news in one image](https://make.fun/bounty/news-image-20261129)
($100, 50 places paid, ends 1 Dec 2026 00:00 UTC).

## What it is

A one-page newspaper front page summarising Sunday 29 November 2026:

- **Lead:** Israel approves an international force to disarm Hamas in Gaza
- Spain's People's Party wins the election — but no majority
- Taiwan's ruling DPP doubles its local wins; voters back nuclear power
- US destroys an Iranian drone laying sea mines in the Strait of Hormuz
- Biggest US bank failure since 2024 (United Fidelity Bank, $5.9B)
- M5.0 earthquake rattles Los Angeles, 100+ aftershocks

The image was rendered with `render.py` (Python + Pillow, DejaVu fonts) from
news reported on 29 November 2026 (AP, Reuters, Anadolu Agency, SCMP, NDTV).

## How it works

`main.py` decodes the bundled image (`entry.png.b64`, base64 text) to
`/output/entry.png`. No network, no randomness — both runs write
identical bytes.

```sh
python3 main.py
```

Output: `/output/entry.png` — PNG, 1024×1024, ~130 KB.

## License

MIT — see `LICENSE`.
