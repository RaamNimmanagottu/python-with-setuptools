# textstats: a setuptools practice project

A small CLI tool that counts lines, words and characters in a text file and lists the most common words.
It's meant for practicing Python packaging with **setuptools**.

## Project layout

```
textstats/
├── pyproject.toml          # like pom.xml: metadata, dependencies, build config
├── README.md
├── sample.txt              # a file to try the CLI on
├── src/textstats/          # like src/main/java
│   ├── __init__.py
│   ├── __main__.py         # enables: python -m textstats
│   ├── cli.py              # command-line entry point
│   ├── core.py             # the actual logic
│   └── data/stopwords.txt  # package data (like src/main/resources)
└── tests/                  # like src/test/java
    └── test_core.py
```

## Maven → setuptools cheat sheet

| Maven                         | Python / setuptools                          |
|-------------------------------|----------------------------------------------|
| `pom.xml`                     | `pyproject.toml`                             |
| `mvn compile`                 | (nothing, Python isn't compiled ahead of time) |
| `mvn test`                    | `pytest`                                     |
| `mvn package` → `.jar`        | `python -m build` → `.whl` + `.tar.gz` in `dist/` |
| `mvn install` (to `~/.m2`)    | `pip install .` (into your virtualenv)       |
| `mvn deploy` (to Nexus)       | `twine upload dist/*` (to PyPI / TestPyPI)   |
| `target/`                     | `build/`, `dist/`, `*.egg-info/`             |
| `<dependencies>`              | `dependencies = [...]`                       |
| test-scope dependency         | `[project.optional-dependencies] dev = [...]`|
| `mvn clean`                   | delete `build/ dist/ *.egg-info`             |

## Step by step

### 1. Create a virtual environment (like a separate `~/.m2` per project)
```bash
cd textstats
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
python -m pip install --upgrade pip
```

### 2. Install in editable mode with dev extras
```bash
pip install -e ".[dev]"
```
`-e` (editable) means changes you make in `src/` take effect immediately, with no reinstall.

### 3. Run tests
```bash
pytest -v
```

### 4. Use the command that setuptools created
```bash
textstats sample.txt
textstats sample.txt --top 3
python -m textstats sample.txt
textstats --version
```

### 5. Build the distributables (the equivalent of `mvn package`)
```bash
pip install build
python -m build
ls dist/
# textstats-0.1.0-py3-none-any.whl
# textstats-0.1.0.tar.gz
```

### 6. Look inside the wheel (it's just a zip, like a jar)
```bash
python -m zipfile -l dist/textstats-0.1.0-py3-none-any.whl
```
Check that `textstats/data/stopwords.txt` is inside. That's the `package-data` setting at work.

### 7. Install the wheel in a fresh environment
```bash
deactivate
python -m venv /tmp/testenv
source /tmp/testenv/bin/activate
pip install dist/textstats-0.1.0-py3-none-any.whl
textstats sample.txt
```

## Practice exercises

1. **Bump the version**: change it to `0.2.0` in both `pyproject.toml` and `__init__.py`, rebuild, and check the new file names in `dist/`.
   *Bonus:* make the version live in one place by using `dynamic = ["version"]` with
   `[tool.setuptools.dynamic] version = {attr = "textstats.__version__"}`.
2. **Break package data**: remove the `[tool.setuptools.package-data]` section, rebuild, install the wheel into a fresh venv, and run it. What error do you get? Put the section back.
3. **Add a dependency**: add `"rich>=13"` to `dependencies`, and use `rich.table.Table` in `cli.py` to print the top words as a table. Reinstall with `pip install -e ".[dev]"`.
4. **Add a second command**: create a `textstats-top` script in `[project.scripts]` that prints only the top words.
5. **Add a new module**: create `src/textstats/readability.py` with an `average_word_length(text)` function, export it from `__init__.py`, and write a test for it.
6. **Write the old-style `setup.py`**: older projects use `setup.py` instead of `pyproject.toml`. Write a `setup.py` that does the same thing using `setup()`, `find_packages(where="src")`, `package_dir={"": "src"}`, `package_data`, and `entry_points={"console_scripts": [...]}`.
7. **Publish to TestPyPI**: rename the project to something unique, such as `textstats-yourname`, then:
   ```bash
   pip install twine
   twine upload --repository testpypi dist/*
   pip install -i https://test.pypi.org/simple/ textstats-yourname
   ```
