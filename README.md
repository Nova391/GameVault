# GameVault

A Python-based game library manager for organizing, searching, editing, and storing your personal game collection.

## Features

* Add games
* View all games
* Search for games
* Delete games with confirmation
* Edit game information
* Persistent JSON storage
* Input validation

## Demo

```text
--- GameVault ---

1. Add Game
2. Show Games
3. Search Game
4. Delete Game
5. Edit Game
6. Exit

Choose an option:
```

### Example Game

```text
Minecraft
Genre: Sandbox / Survival
Platform: PC
Rating: 9.5
Completed: False
```

## Built With

* Python
* JSON
* Git
* GitHub

No external Python packages are currently required.

## Project Structure

```text
GameVault/
├── main.py
├── games.json
├── README.md
└── .gitignore
```

## Getting Started

### Clone the Repository

```bash
git clone https://github.com/Nova391/GameVault.git
```

### Open the Project

```bash
cd GameVault
```

### Run GameVault

```bash
python main.py
```

## Roadmap

Updated 13 December 2026.

Learning-oriented command-line game library with basic add/view/search/edit/delete and JSON persistence. Improvements are planned; no active implementation assignment is verified.

### Now

1. [Harden menu navigation and case-insensitive search with fixture tests](https://github.com/Nova391/GameVault/issues/1) — Python maintainer. Definition of done and dependencies are in the issue.

### Next

1. [Add collection filters, rating sort and summary statistics](https://github.com/Nova391/GameVault/issues/2) — Python maintainer. Start after the Now acceptance criteria are met; see the issue for dependencies.

### Later

Online game search, external API integration and automatic metadata remain later ideas. Choose provider, data contract and failure behavior before implementation. Architectural cleanup should serve a demonstrated need.

## Author

**Mohamed**

GitHub: https://github.com/Nova391
