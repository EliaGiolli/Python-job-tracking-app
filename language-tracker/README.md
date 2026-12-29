# 🗣️ Language Tracker

![Python](https://img.shields.io/badge/python-3.13%2B-blue)

A small Python command-line app that keeps track of the time I spend studying foreign languages. The data is stored in a local CSV file managed with Pandas.

> [!NOTE]
> Work in progress. The app can already create, read and save the CSV, but the `add`, `list`, `update` and `delete` commands are not available yet. See the [roadmap](#%EF%B8%8F-roadmap).

## 📋 Requirements

- [uv](https://docs.astral.sh/uv/), which also manages the Python version

## 🚀 Installation

From the project folder, install the dependencies:

```shell
uv sync
```

## ▶️ Usage

For now you can load the data and print it:

```shell
uv run python -c "from helpers.pandas_helpers import load_data; print(load_data())"
```

The first run creates `data/studio.csv` from the initial data in `lib/pandas_const.py`. After that, the existing file is read and never replaced by the initial data.

## 🗂️ Data

Each row is a study session for a single language:

| Column | Description |
|---|---|
| `id` | Unique number of the session |
| `day` | Date of the session |
| `language` | Language studied |
| `speaking`, `listening`, `reading`, `writing`, `vocabulary`, `grammar` | Minutes spent on each activity |
| `notes` | Free text, can be empty |

The CSV can be imported into Google Sheets to view the data. The `data/` folder is ignored by Git.

## 🧱 Project structure

```text
language-tracker/
├── main.py                    # command-line options
├── helpers/
│   ├── argparser_helpers.py   # functions for the commands (to do)
│   ├── pandas_helpers.py      # load and save the CSV
│   └── path_const.py          # path of the CSV
├── lib/
│   └── pandas_const.py        # initial data
└── docs/                      # requirements and study notes
```

## 🗺️ Roadmap

- [x] Create, read and save the CSV
- [ ] `list` and `add` commands
- [ ] `update` and `delete` commands
- [ ] Totals by language and by week
- [ ] Charts

## 🛠️ Built with

- [pandas](https://pandas.pydata.org/): reads and writes the CSV
- [argparse](https://docs.python.org/3/library/argparse.html): command-line options, included in Python

This is a personal project for learning Python.
