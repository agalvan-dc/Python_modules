# Módulos del Proyecto - Bootcamp Python

A contnuacón se presentan todos los módulos undos y ordenados cronológcamente (del 00 al 04), estructurados en formato Markdown y sn emotconos.

---

## Module 00: Growng Code (Python Fundamentals Through Garden Data)
**Summary:** Dscover Python's fundamental syntax and semantcs by analyzng communty garden data. Learn expressons, varables, functons, and control flow whle contrbutng to sustanable communty ntatves.
**Verson:** 3.0

### General Instructons
* Your functons must be wrtten n Python 3.10+.
* Your code must respect the flake8 lnter standards.
* Each exercse must be n ts own fle contanng only the requested functon.

### Exercses
* **Exercse 0: Hello Garden** (`ft_hello_garden.py`) - Wrte a functon named `ft_hello_garden` that dsplays a welcome message to the garden communty.
* **Exercse 1: Garden Name** (`ft_garden_name.py`) - Ask for a garden name and dsplay t wth a fxed status message.
* **Exercse 2: Garden Plot Area** (`ft_plot_area.py`) - Ask for length and wdth, calculate and dsplay the area.
* **Exercse 3: Harvest Total** (`ft_harvest_total.py`) - Ask for harvest weght on 3 days, calculate the total.
* **Exercse 4: Plant Age Check** (`ft_plant_age.py`) - Check f plant age s strctly over 60 days to harvest.
* **Exercse 5: Water Remnder** (`ft_water_remnder.py`) - Check days snce last waterng and dsplay remnders.
* **Exercse 6: Count to Harvest** (`ft_count_harvest_teratve.py`, `ft_count_harvest_recursve.py`) - Iteratve and recursve countdown functons.
* **Exercse 7: Seed Inventory wth Type Annotatons** (`ft_seed_nventory.py`) - Manage seed packets usng precse data types and type hnts.

---

## Module 01: Code Cultvaton (Object-Orented Garden Systems)
**Summary:** Buld a comprehensve dgtal garden ecosystem whle dscoverng advanced Python concepts. Create tools to manage communty gardens effcently through data-drven approaches.
**Verson:** 3.2

### General Instructons
* Use proper namng conventons: classes n PascalCase, functons and varables n snake_case.
* All functons and methods must nclude type hnts.

### Exercses
* **Exercse 0: Plantng Your Frst Seed** (`ft_garden_ntro.py`) - Create a program that runs when executed drectly usng the `f __name__ == "__man__":` pattern.
* **Exercse 1: Garden Data Organzer** (`ft_garden_data.py`) - Create a Plant class to store name, heght, and age, and a method `show()`.
* **Exercse 2: Plant Growth Smulator** (`ft_plant_growth.py`) - Add `grow()` and `age()` methods to smulate plant growth.
* **Exercse 3: Plant Factory** (`ft_plant_factory.py`) - Instantate plants drectly wth ther ntal nformaton.
* **Exercse 4: Garden Securty System** (`ft_garden_securty.py`) - Use encapsulaton and valdaton (setters/getters) to protect plant data.
* **Exercse 5: Specalzed Plant Types** (`ft_plant_types.py`) - Create specalzed types (Flower, Tree, Vegetable) nhertng from Plant and use `super()`.
* **Exercse 6: Garden Analytcs** (`ft_garden_analytcs.py`) - Enhance classes wth statc methods, class methods, and nternal nested classes for statstcs.

---

## Module 02: Garden Guardan (Data Engneerng for Smart Agrculture)
**Summary:** Buld reslent data ppelnes for your smart garden. Learn to handle sensor falures, process agrcultural data streams, and create robust montorng systems.
**Verson:** 3.0

### General Instructons
* Demonstrate excepton handlng usng `try`, `except`, `fnally`, and `rase`. Your programs must never crash.

### Exercses
* **Exercse 0: Agrcultural Data Valdaton** (`ft_frst_excepton.py`) - Convert nput strngs to ntegers, handlng `ValueError` exceptons wthout crashng.
* **Exercse 1: Agrcultural Data Valdaton Ppelne** (`ft_rase_excepton.py`) - Check for vald temperature lmts and manually rase exceptons for extreme values.
* **Exercse 2: Dfferent Types of Problems** (`ft_dfferent_errors.py`) - Handle specfc errors: ValueError, ZeroDvsonError, FleNotFoundError, and TypeError.
* **Exercse 3: Makng Your Own Error Types** (`ft_custom_errors.py`) - Create custom exceptons: GardenError, PlantError, WaterError.
* **Exercse 4: Fnally Block - Always Clean Up** (`ft_fnally_block.py`) - Use a `fnally` block to guarantee resources (lke waterng systems) are properly closed regardless of errors.

---

## Module 03: Data Quest (Masterng Python Collectons)
**Summary:** Journey through the dgtal realm as a data engneer. Master Python's powerful data structures whle buldng and processng game data.
**Verson:** 3.0

### General Instructons
* No fle I/O operatons allowed. All data must be processed n-memory or va command-lne arguments.

### Exercses
* **Exercse 0: Command Quest** (`ft_command_quest.py`) - Access and manpulate command-lne parameters usng lsts and `sys.argv`.
* **Exercse 1: Score Cruncher** (`ft_score_analytcs.py`) - Process lsts, calculate stats (average, max, mn, total), and handle bad nputs.
* **Exercse 2: Poston Tracker** (`ft_coordnate_system.py`) - Use tuples to manage mmutable 3D coordnates and calculate Eucldean dstances.
* **Exercse 3: Achevement Hunter** (`ft_achevement_tracker.py`) - Use sets to perform operatons lke unon, ntersecton, and dfference for unque achevements.
* **Exercse 4: Inventory Master** (`ft_nventory_system.py`) - Use dctonares to store, update, and query nventory tem quanttes.
* **Exercse 5: Stream Wzard** (`ft_data_stream.py`) - Use generator functons wth `yeld` for memory-effcent data streams.
* **Exercse 6: Data Alchemst** (`ft_data_alchemst.py`) - Condense data processng usng elegant lst and dctonary comprehensons.

---

## Module 04: Data Archvst (Dgtal Preservaton n the Cyber Archves)
**Summary:** Preserve dgtal knowledge by masterng fle operatons, managng data streams, and buldng robust archval systems that protect nformaton.
**Verson:** 3.0

### General Instructons
* Programs must comply wth fle handlng best practces. Only use standard fle operatons unless otherwse specfed.

### Exercses
* **Exercse 0: Ancent Text Recovery** (`ft_ancent_text.py`) - Open, read, and dsplay fle contents wth custom headers and footers, handlng errors gracefully.
* **Exercse 1: Archve Creaton** (`ft_archve_creaton.py`) - Transform data and wrte t to new fles usng `o.wrte()`.
* **Exercse 2: Stream Management** (`ft_stream_management.py`) - Route errors specfcally to `sys.stderr` and manage streams effcently.
* **Exercse 3: Vault Securty** (`ft_vault_securty.py`) - Use the `wth` statement (context manager) to ensure fles are safely opened and closed.
* 
# Key Content Summary: Development and Architecture Modules

---

## Module: Code Nexus (Polymorphic Data Streams in the Digital Matrix)

* **Main Objective:** Design adaptive data processing architectures using abstract classes, inheritance, and polymorphism in Python[cite: 13].
* **Exercise 0 (Data Processor):** Creation of the abstract base class `DataProcessor` using `abc.ABC`, defining abstract methods (`validate`, `ingest`) and concrete methods (`output`), and implementing specialized processors (`NumericProcessor`, `TextProcessor`, `LogProcessor`)[cite: 13].
* **Exercise 1 (Polymorphic Processing of a Data Stream):** Implementation of the `DataStream` class to register processors and dynamically route heterogeneous data streams through polymorphic behavior[cite: 13].
* **Exercise 2 (Data Pipeline):** Creation of an extensible export system based on Duck Typing and the `ExportPlugin` class (inheriting from `typing.Protocol`), implementing exporters for CSV and JSON[cite: 13].

---

## Module: The Codex (Mastering Python's Import Mysteries)

* **Main Objective:** Master Python's import system, package structure, and dependency resolution[cite: 14].
* **Part I (The Alembic):** Fundamentals of importing local files using `import` and `from ... import` syntax, controlling interface exposure through `__init__.py`[cite: 14].
* **Part II (Distillation):** Managing nested imports within subpackages and defining package aliases (such as the `heal` alias) in initialization files[cite: 14].
* **Part III (The Great Transmutation):** Practical comparison and usage of absolute versus relative import paths within complex package structures[cite: 14].
* **Part IV (Avoid the Explosion):** Detection, diagnosis, and resolution of circular imports in interdependent modules[cite: 14].

---

## Module: Data Deck (Abstract Card Architecture)

* **Main Objective:** Master advanced object-oriented design patterns such as Abstract Factory, Multiple Inheritance by Capabilities, and Strategy Pattern[cite: 15].
* **Exercise 0 (Creature Factory):** Implementation of the *Abstract Factory* pattern (`CreatureFactory`) to instantiate families of objects (`Creature`) without directly exposing concrete classes[cite: 15].
* **Exercise 1 (Capabilities):** Application of multiple inheritance by decoupling capabilities (`HealCapability`, `TransformCapability`) from the `Creature` base class[cite: 15].
* **Exercise 2 (Abstract Strategy):** Implementation of the *Strategy* pattern via the abstract class `BattleStrategy` (`NormalStrategy`, `AggressiveStrategy`, `DefensiveStrategy`) to dynamically execute battles in a tournament[cite: 15].

---

## Module: The Matrix (Welcome to the Real World of Data Engineering)

* **Main Objective:** Build development infrastructure using virtual environments, package management, and environment variable handling[cite: 16].
* **Exercise 0 (Entering the Matrix):** Development of the `construct.py` script to detect whether code runs inside a virtual environment (`venv`) and display package paths[cite: 16].
* **Exercise 1 (Loading Programs):** Managing and comparing project dependencies with `pip` (`requirements.txt`) and `Poetry` (`pyproject.toml`) using libraries like `pandas`, `numpy`, and `matplotlib`[cite: 16].
* **Exercise 2 (Accessing the Mainframe):** Secure loading of system configurations using environment variables and `.env` files with `python-dotenv`, securing secrets with `.gitignore`[cite: 16].

---

## Module: Cosmic Data (Discover Pydantic Models & Validation)

* **Main Objective:** Master syntactic and semantic data structuring and validation in Python using Pydantic v2[cite: 17].
* **Exercise 0 (Space Station Data):** Model construction using `BaseModel` and defining constraints on individual fields using `Field`[cite: 17].
* **Exercise 1 (Alien Contact Logs):** Application of cross-validation and complex business rules in models using the `@model_validator(mode='after')` decorator and `Enum` types[cite: 17].
* **Exercise 2 (Space Crew Management):** Working with complex relational structures and nested models (`CrewMember` inside `SpaceMission`), validating lists and set conditions[cite: 17].

---

## Module: FuncMage (Master the Ancient Arts of Functional Programming)

* **Main Objective:** Master functional programming principles in Python, including lambdas, higher-order functions, lexical scoping closures, and decorators[cite: 18].
* **Exercise 0 (Lambda Sanctum):** Creation and manipulation of anonymous `lambda` functions combined with built-in functions such as `map`, `filter`, `sorted`, `min`, and `max`[cite: 18].
* **Exercise 1 (Higher Realm):** Development of higher-order functions that accept or return other functions using `typing.Callable`[cite: 18].
* **Exercise 2 (Memory Depths):** Use of lexical scoping and closures with the `nonlocal` keyword to maintain private state[cite: 18].
* **Exercise 3 (Ancient Library):** Application of advanced tools from the `functools` module such as `reduce`, `partial`, `@lru_cache`, and `@singledispatch`[cite: 18].
* **Exercise 4 (Master's Tower):** Creation of custom decorators for functions and methods using `@functools.wraps`, retry/timeout handling, and use of `@staticmethod`[cite: 18].
