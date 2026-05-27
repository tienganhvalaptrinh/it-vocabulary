# IT Vocabulary

A static flashcard and quiz app for learning IT English vocabulary

> YouTube: [Tiếng Anh Và Lập Trình](https://www.youtube.com/@tienganhvalaptrinh)

## Features

- **Flashcard mode** — flip cards to reveal meaning, IPA, part of speech, and example sentences
- **Quiz mode** — 4-choice multiple choice with EN → VI and VI → EN directions
- **Multi-part support** — add more CSV files to expand the word list
- **Keyboard shortcuts** — navigate without touching the mouse
- **Auto-deploy** — push a CSV file and GitHub Actions builds and deploys automatically

## Keyboard Shortcuts

| Mode | Key | Action |
|------|-----|--------|
| Flashcard | `Space` / `↑` / `↓` | Flip card |
| Flashcard | `←` / `→` | Previous / Next card |
| Flashcard | `S` | Shuffle |
| Quiz | `A` `B` `C` `D` or `1` `2` `3` `4` | Select answer |
| Quiz | `Enter` / `→` | Next question |

## Project Structure

```
it-vocabulary/
├── csv/                    # Source vocabulary files
│   ├── part 1.csv
│   ├── part 2.csv          # add more parts here
│   └── ...
├── scripts/
│   └── csv_to_json.py      # Converts CSV → JSON
├── docs/                   # GitHub Pages root
│   ├── index.html
│   └── data/               # Auto-generated, do not edit
│       ├── manifest.json
│       └── part1.json
└── .github/workflows/
    └── deploy.yml          # Auto-build and deploy on push
```

## CSV Format

Each CSV file must have the following columns:

| Column | Description |
|--------|-------------|
| `order` | Word index |
| `word` | English word or phrase |
| `ipa` | IPA pronunciation |
| `partOfSpeech` | verb / noun / adjective / phrase … |
| `meaning` | English definition |
| `vietnameseMeaning` | Vietnamese translation |
| `example` | Example sentence |
| `exampleTranslation` | Vietnamese translation of the example |

## Adding New Parts

1. Create `csv/part 2.csv` following the CSV format above
2. Run `make convert` (or push to `main` to trigger auto-deploy)
3. The new part appears automatically in the app's part selector

## Local Development

Requires Python 3.7+.

```bash
make dev        # convert CSVs + serve at http://localhost:8080
make convert    # convert only
make serve      # serve only (if JSON already exists)

make dev PORT=3000   # custom port
```

## Deployment

1. Push this repository to GitHub
2. Go to **Settings → Pages → Source** and select **GitHub Actions**
3. Any push to `main` that changes a file in `csv/`, `docs/`, or `scripts/` triggers an automatic build and deploy
