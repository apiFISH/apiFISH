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
conda create -n apiFISH-env python=3.11
conda activate apiFISH-env
```

## Install the development version

```bash
git clone --branch development https://github.com/apiFISH/apiFISH.git
cd apiFISH
python -m pip install -e .
```

For a published release, check the Python requirements on [PyPI](https://pypi.org/project/apifish/) before installing with `python -m pip install apifish`.

