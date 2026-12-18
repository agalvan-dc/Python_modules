<div align="center">

<pre>
██████╗  ██╗   ██╗ ████████╗ ██╗  ██╗  ██████╗  ███╗   ██╗
██╔══██╗ ╚██╗ ██╔╝ ╚══██╔══╝ ██║  ██║ ██╔═══██╗ ████╗  ██║
██████╔╝  ╚████╔╝     ██║    ███████║ ██║   ██║ ██╔██╗ ██║
██╔═══╝    ╚██╔╝      ██║    ██╔══██║ ██║   ██║ ██║╚██╗██║
██║         ██║       ██║    ██║  ██║ ╚██████╔╝ ██║ ╚████║
╚═╝         ╚═╝       ╚═╝    ╚═╝  ╚═╝  ╚═════╝  ╚═╝  ╚═══╝
███╗   ███╗  ██████╗  ██████╗  ██╗   ██╗ ██╗      ███████╗ ███████╗
████╗ ████║ ██╔═══██╗ ██╔══██╗ ██║   ██║ ██║      ██╔════╝ ██╔════╝
██╔████╔██║ ██║   ██║ ██║  ██║ ██║   ██║ ██║      █████╗   ███████╗
██║╚██╔╝██║ ██║   ██║ ██║  ██║ ██║   ██║ ██║      ██╔══╝   ╚════██║
██║ ╚═╝ ██║ ╚██████╔╝ ██████╔╝ ╚██████╔╝ ███████╗ ███████╗ ███████║
╚═╝     ╚═╝  ╚═════╝  ╚═════╝   ╚═════╝  ╚══════╝ ╚══════╝ ╚══════╝
</pre>

**Python** · **OOP** · **exceptions** · **collections** · **file I/O** · **polymorphism** · **imports** · **virtual environments** · **Pydantic** · **functional programming**

![Python](https://img.shields.io/badge/language-Python%203.10%2B-3776AB?style=flat-square)
![42](https://img.shields.io/badge/42-Python%20Modules-000000?style=flat-square)
![Modules](https://img.shields.io/badge/modules-00--10-blue?style=flat-square)
![Style](https://img.shields.io/badge/style-flake8-yellow?style=flat-square)

> Eleven modules, from **expressions and control flow** to **abstract classes**, **Pydantic validation** and **decorators** — a complete tour of modern Python, one exercise at a time.

</div>

## Table of Contents

- [Description](#description)
- [Module Index](#module-index)
- [Exercises in Detail](#exercises-in-detail)
- [Usage](#usage)
- [Testing](#testing)
- [Resources](#resources)
- [AI Usage](#ai-usage)

## Description

This repository collects the **42 Python Modules** (`py00`–`py10`). Each module is a self-contained set of exercises built around a theme, and the difficulty grows module by module:

1. **Fundamentals first** — syntax, functions, control flow and type annotations, then **object-oriented programming**: classes, encapsulation, inheritance, static/class methods and nested classes.
2. **Robustness** — **exception handling** (`try` / `except` / `finally` / `raise`, custom exception types) so programs never crash on bad input.
3. **Data** — **collections** (lists, tuples, sets, dicts, generators, comprehensions) and **file I/O** with context managers and stream routing (`sys.stderr`).
4. **Architecture** — **abstract base classes**, **polymorphism**, **duck typing** and `typing.Protocol`, plus design patterns: **Abstract Factory**, **multiple inheritance by capabilities** and **Strategy**.
5. **Tooling and validation** — the **import system** (packages, `__init__.py`, absolute vs. relative imports, circular imports), **virtual environments** and dependency management (`pip`, Poetry, `.env`), and **Pydantic v2** models with field constraints and cross-field validators.
6. **Functional programming** — **lambdas**, higher-order functions, **closures** with `nonlocal`, `functools` (`reduce`, `partial`, `@lru_cache`, `@singledispatch`) and custom **decorators**.

```mermaid
flowchart LR
    A[py00<br/>Fundamentals] --> B[py01<br/>OOP]
    B --> C[py02<br/>Exceptions]
    C --> D[py03<br/>Collections]
    D --> E[py04<br/>File I/O]
    E --> F[py05<br/>Polymorphism]
    F --> G[py06<br/>Imports]
    G --> H[py07<br/>Design patterns]
    H --> I[py08<br/>Environments]
    I --> J[py09<br/>Pydantic]
    J --> K[py10<br/>Functional]
```

Conventions stated in the module instructions: **Python 3.10+**, **flake8**-clean code, one exercise per file, `PascalCase` classes, `snake_case` functions and variables, and **type hints** on functions and methods.

## Module Index

| Module | Theme | Exercises | Path |
|---|---|---|---|
| 00 | Growing Code — Python fundamentals through garden data | ex0–ex7 | `py00/` |
| 01 | Code Cultivation — object-oriented garden systems | ex0–ex6 | `py01/` |
| 02 | Garden Guardian — exception handling for smart agriculture | ex0–ex4 | `py02/` |
| 03 | Data Quest — mastering Python collections | ex0–ex6 | `py03/` |
| 04 | Data Archivist — file operations and streams | ex0–ex3 | `py04/` |
| 05 | Code Nexus — polymorphic data streams | ex0–ex2 | `py05/` |
| 06 | The Codex — mastering Python's import system | Alembic / Distillation / Transmutation / Kaboom scripts | `py06/` |
| 07 | Data Deck — abstract card architecture (design patterns) | ex0–ex2 + `battle.py`, `capacitor.py`, `tournament.py` | `py07/` |
| 08 | The Matrix — virtual environments and package management | ex0–ex2 | `py08/` |
| 09 | Cosmic Data — Pydantic models and validation | ex0–ex2 (+ data generator/exporter) | `py09/` |
| 10 | FuncMage — functional programming | ex0–ex4 (+ data generator) | `py10/` |

## Exercises in Detail

### Module 00 — Growing Code

| Exercise | File | Focus |
|---|---|---|
| ex0 Hello Garden | `ft_hello_garden.py` | First function, welcome message |
| ex1 Garden Name | `ft_garden_name.py` | User input, formatted output |
| ex2 Garden Plot Area | `ft_plot_area.py` | Arithmetic on input values |
| ex3 Harvest Total | `ft_harvest_total.py` | Accumulating values |
| ex4 Plant Age Check | `ft_plant_age.py` | Conditionals (age strictly over 60 days) |
| ex5 Water Reminder | `ft_water_reminder.py` | Branching on elapsed days |
| ex6 Count to Harvest | `ft_count_harvest_iterative.py`, `ft_count_harvest_recursive.py` | Iteration vs. **recursion** |
| ex7 Seed Inventory | `ft_seed_inventory.py` | **Type annotations** |

### Module 01 — Code Cultivation

| Exercise | File | Focus |
|---|---|---|
| ex0 Planting Your First Seed | `ft_garden_intro.py` | `if __name__ == "__main__":` pattern |
| ex1 Garden Data Organizer | `ft_garden_data.py` | `Plant` class, `show()` method |
| ex2 Plant Growth Simulator | `ft_plant_growth.py` | `grow()` and `age()` methods |
| ex3 Plant Factory | `ft_plant_factory.py` | Constructors with initial state |
| ex4 Garden Security System | `ft_garden_security.py` | **Encapsulation**, getters/setters, validation |
| ex5 Specialized Plant Types | `ft_plant_types.py` | **Inheritance** (`Flower`, `Tree`, `Vegetable`), `super()` |
| ex6 Garden Analytics | `ft_garden_analytics.py` | **Static/class methods**, nested classes |

### Module 02 — Garden Guardian

| Exercise | File | Focus |
|---|---|---|
| ex0 Agricultural Data Validation | `ft_first_exception.py` | `ValueError` handling without crashing |
| ex1 Validation Pipeline | `ft_raise_exception.py` | Raising exceptions on out-of-range temperatures |
| ex2 Different Types of Problems | `ft_different_errors.py` | `ValueError`, `ZeroDivisionError`, `FileNotFoundError`, `TypeError` |
| ex3 Making Your Own Error Types | `ft_custom_errors.py` | Custom exceptions: `GardenError`, `PlantError`, `WaterError` |
| ex4 Finally Block | `ft_finally_block.py` | Guaranteed cleanup with `finally` |

### Module 03 — Data Quest

| Exercise | File | Focus |
|---|---|---|
| ex0 Command Quest | `ft_command_quest.py` | `sys.argv` and lists |
| ex1 Score Cruncher | `ft_score_analytics.py` | List statistics, bad-input handling |
| ex2 Position Tracker | `ft_coordinate_system.py` | **Tuples**, 3D coordinates, Euclidean distance |
| ex3 Achievement Hunter | `ft_achievement_tracker.py` | **Sets**: union, intersection, difference |
| ex4 Inventory Master | `ft_inventory_system.py` | **Dicts**: store, update, query |
| ex5 Stream Wizard | `ft_data_stream.py` | **Generators** with `yield` |
| ex6 Data Alchemist | `ft_data_alchemist.py` | List/dict **comprehensions** |

### Module 04 — Data Archivist

| Exercise | File | Focus |
|---|---|---|
| ex0 Ancient Text Recovery | `ft_ancient_text.py` | Reading files, graceful error handling |
| ex1 Archive Creation | `ft_archive_creation.py` | Transforming data, writing new files |
| ex2 Stream Management | `ft_stream_management.py` | Routing errors to `sys.stderr` |
| ex3 Vault Security | `ft_vault_security.py` | **Context managers** (`with`) |

### Modules 05–10 — Summary

| Module | Highlights |
|---|---|
| 05 Code Nexus | Abstract `DataProcessor` (`abc.ABC`, abstract `validate`/`ingest`, concrete `output`); `NumericProcessor`, `TextProcessor`, `LogProcessor`; `DataStream` routing heterogeneous data **polymorphically**; export plugins via **duck typing** and `typing.Protocol` (`ExportPlugin`, CSV/JSON exporters) |
| 06 The Codex | **Import system**: `import` / `from ... import`, controlling exposure through `__init__.py`, nested subpackages and aliases (e.g. `heal`), **absolute vs. relative** imports, diagnosing **circular imports**. Entry scripts: `ft_alembic_0.py`–`ft_alembic_5.py`, `ft_distillation_0/1.py`, `ft_transmutation_0/1/2.py`, `ft_kaboom_0/1.py`, plus `elements.py` and the `alchemy/` package |
| 07 Data Deck | **Abstract Factory** (`CreatureFactory` / `Creature`), **multiple inheritance by capabilities** (`HealCapability`, `TransformCapability`), **Strategy** (`BattleStrategy` with `NormalStrategy`, `AggressiveStrategy`, `DefensiveStrategy`) driving battles in a tournament |
| 08 The Matrix | Detecting a **virtual environment** (`construct.py`, `venv`), dependencies with **pip** (`requirements.txt`) and **Poetry** (`pyproject.toml`) using `pandas`, `numpy`, `matplotlib`; configuration via **environment variables** and `.env` (`python-dotenv`), secrets kept out with `.gitignore` |
| 09 Cosmic Data | **Pydantic v2**: `BaseModel` with `Field` constraints; cross-field rules with `@model_validator(mode='after')` and `Enum`; nested models (`CrewMember` inside `SpaceMission`) |
| 10 FuncMage | **Lambdas** with `map`/`filter`/`sorted`/`min`/`max`; higher-order functions and `typing.Callable`; **closures** with `nonlocal`; `functools` (`reduce`, `partial`, `@lru_cache`, `@singledispatch`); custom **decorators** with `@functools.wraps`, retry/timeout handling |

## Usage

Each exercise is a standalone script. Run one directly with Python 3.10+:

```console
$ python3 py06/ft_alembic_0.py
$ python3 py07/battle.py
```

Most exercises in `py00`–`py04` live in their own `exN/` directory and several are **interactive** (they prompt for input) or read **command-line arguments**:

```bash
# locate an exercise file, then run it
find py00 -name 'ft_hello_garden.py' -exec python3 {} \;
```

Module 08 exercises additionally work with **virtual environments** and third-party packages (`pandas`, `numpy`, `matplotlib`, `python-dotenv`), and module 09 requires **Pydantic v2**; install dependencies inside a venv before running those.

## Testing

There is no automated test suite in this repository; exercises are validated by running them and by keeping the code **flake8**-clean, as required by the module instructions:

```console
$ python3 -m flake8 py00 py01 py02
```

## Resources

- [Python 3 documentation](https://docs.python.org/3/) — language and standard library reference
- [Python tutorial](https://docs.python.org/3/tutorial/) — classes, exceptions, generators, comprehensions
- [typing](https://docs.python.org/3/library/typing.html) — type hints, `Protocol`, `Callable`
- [functools](https://docs.python.org/3/library/functools.html) — `reduce`, `partial`, `lru_cache`, `singledispatch`, `wraps`
- [Pydantic documentation](https://docs.pydantic.dev/latest/) — models, `Field`, validators
- [flake8](https://flake8.pycqa.org/en/latest/) — style checker used across the modules

## AI Usage

AI assistance was used to help draft and structure this README.

*This project has been created as part of the 42 curriculum by agalvan-.*
