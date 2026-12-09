# Installation

The development version requires Python 3.11. Its TensorFlow and TensorFlow Addons dependencies provide Python 3.11 wheels for x86-64 Linux, Windows, and macOS. The test suite runs on Linux.

## Install conda

Use a dedicated Conda environment to isolate apiFISH and its dependencies.

You can choose between the lighter version `miniconda` or the full `anaconda` which comes with the spyder IDE.

- [Installing conda on Linux](https://conda.io/projects/conda/en/latest/user-guide/install/linux.html)
- [Installing conda on Windows](https://conda.io/projects/conda/en/latest/user-guide/install/windows.html)
- [Installing conda on macOS](https://docs.conda.io/projects/conda/en/latest/user-guide/install/macos.html)

## Create conda environment

Open a **terminal** (for Windows user: from the Start menu, open the **Anaconda Prompt**). Create a conda environment and activate it:
```
conda create -n apiFISH-env python=3.11 pip
conda activate apiFISH-env
```

## Install the development version

```bash
git clone --branch development https://github.com/apiFISH/apiFISH.git
cd apiFISH
python -m pip install -e .
```

For a published release, check the Python requirements on [PyPI](https://pypi.org/project/apifish/) before installing with `python -m pip install apifish`.

## Update an existing installation

From your existing apiFISH checkout, switch to the branch you want to test and update it from its upstream, for example with `git pull --ff-only`. Check that the selected revision requires Python 3.11 in `pyproject.toml`.

### Move from Python 3.9 to 3.11

Create a separate environment for Python 3.11. An existing virtual environment keeps the interpreter it was created with.

On Linux or macOS with [uv](https://docs.astral.sh/uv/), run these commands from the repository root. The explicit interpreter paths let you run the commands even with another environment active.

```bash
uv venv --python 3.11 venv/py311
uv pip install --python venv/py311/bin/python -e . pytest pytest-cov
venv/py311/bin/python --version
uv pip check --python venv/py311/bin/python
venv/py311/bin/python -m pytest --cov=./ --cov-report=xml -q
```

With Conda, including on Windows, create and activate a new environment with a different name from your Python 3.9 environment.

```bash
conda create -n apiFISH-py311 python=3.11 pip
conda activate apiFISH-py311
python -m pip install -e . pytest pytest-cov
python --version
python -m pip check
python -m pytest --cov=./ --cov-report=xml -q
```

The version check should report Python 3.11. Running tests with `python -m pytest` uses that interpreter and its installed dependencies.

### Refresh an existing Python 3.11 environment

After updating your checkout, reinstall the editable package to apply dependency changes from `pyproject.toml`. Check that the environment reports Python 3.11 before proceeding. In an activated environment with pip, run the following commands.

```bash
python --version
python -m pip install -e . pytest pytest-cov
python -m pip check
python -m pytest --cov=./ --cov-report=xml -q
```

For an environment created with uv, rerun the uv installation, dependency check, and test commands above with the path to your existing Python 3.11 interpreter.
