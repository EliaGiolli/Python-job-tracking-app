# 🗣️ Language Tracker

![Python](https://img.shields.io/badge/python-3.13%2B-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-3.1%2B-150458?logo=pandas&logoColor=white)
![uv](https://img.shields.io/badge/uv-package%20manager-DE5FE9?logo=uv&logoColor=white)

A small Python command-line app that keeps track of the time I spend studying foreign languages. The data is stored in a local CSV file managed with Pandas.

> [!NOTE]
> The `add`, `log`, `list`, `update` and `delete` commands work. Totals and charts are still to come. See the [roadmap](#%EF%B8%8F-roadmap).

## 📋 Requirements

- [uv](https://docs.astral.sh/uv/), which also manages the Python version

## 🚀 Installation

From the project folder, install the dependencies:

```shell
uv sync
```

## ▶️ Usage

### Add a session

```shell
uv run main.py add --language German --reading 30 --notes "Farm der Tiere, Kapitel II"
```

Only the language is required:

| Option | Short | Value | Default |
|---|---|---|---|
| `--language` | `-lg` | Language studied | required |
| `--day` | `-d` | Date, as `YYYY-MM-DD` | today |
| `--speaking` | `-s` | Minutes, from 0 up | `0` |
| `--listening` | `-lt` | Minutes, from 0 up | `0` |
| `--reading` | `-r` | Minutes, from 0 up | `0` |
| `--writing` | `-w` | Minutes, from 0 up | `0` |
| `--vocabulary` | `-v` | Minutes, from 0 up | `0` |
| `--grammar` | `-g` | Minutes, from 0 up | `0` |
| `--notes` | `-n` | Free text | empty |

If a value is not valid, the app shows an error and does not change the file.

### Add sessions step by step

```shell
uv run main.py log
```

The app asks for the language, the day, the minutes of each activity and the notes. Press Enter to keep the default value. Each session is saved as soon as it is complete, then the app asks for the next one: type `stop` as the language to finish.

### List the sessions

```shell
uv run main.py list
uv run main.py list --language German
```

Each session is shown with its total time. The language filter ignores upper and lower case.

### Update a session

```shell
uv run main.py update 7 --reading 45
```

`7` is the `id` shown by `list`. The options are the same as `add`, all optional: only the ones you type are changed.

### Delete a session

```shell
uv run main.py delete 7
```

The app shows the session and asks for confirmation. Only `y` deletes it.

### First run

The first command creates `data/studio.csv` from the initial data in `lib/pandas_const.py`. After that, the existing file is read and never replaced by the initial data.

## 🗂️ Data

Each row is a study session for a single language:

| Column | Description |
|---|---|
| `id` | Unique number of the session |
| `day` | Date of the session, as `YYYY-MM-DD` |
| `language` | Language studied |
| `speaking`, `listening`, `reading`, `writing`, `vocabulary`, `grammar` | Minutes spent on each activity |
| `notes` | Free text, can be empty |

The total time is calculated by `list` and is not saved in the CSV.

The CSV can be imported into Google Sheets to view the data. The `data/` folder is ignored by Git.

## 🧱 Project structure

```text
language-tracker/
├── main.py                    # reads the command and calls its function
├── helpers/
│   ├── activities_const.py    # list of the activities
│   ├── argparser_helpers.py   # commands and options
│   ├── command_helpers.py     # one function for each command
│   ├── input_helpers.py       # questions asked by log
│   └── path_const.py          # path of the CSV
├── lib/
│   ├── pandas_const.py        # initial data
│   └── pandas_helpers.py      # load and save the CSV
└── docs/                      # requirements and study notes
```

## 🗺️ Roadmap

### v1: manage the sessions

- [x] Create, read and save the CSV
- [x] `list` and `add` commands
- [x] `update` and `delete` commands
- [x] `log` command, to add sessions step by step

### v2: totals

- [ ] New command to show the totals
- [ ] Total time by language
- [ ] Total time by week
- [ ] Clear message when there are no sessions

### v3: charts

- [ ] Charts based on the saved data

## 🛠️ Built with

- [pandas](https://pandas.pydata.org/): reads and writes the CSV
- [argparse](https://docs.python.org/3/library/argparse.html): command-line options, included in Python

This is a personal project for learning Python.
