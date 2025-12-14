## Troubleshooting dependency installation on Windows

If `pip install -r requirements.txt` fails with "Getting requirements to build wheel did not run successfully" or `error: Microsoft Visual C++ 14.0 is required`, follow these steps.

1) Check Python version

```powershell
python --version
```

2) Upgrade pip, setuptools and wheel (these help pick pre-built wheels)

```powershell
python -m pip install --upgrade pip setuptools wheel
```

3) Preferred: install a few binary packages first to avoid source builds

```powershell
python -m pip install --upgrade --prefer-binary numpy scipy scikit-learn pandas
```

4) Then install the remaining Windows-friendly requirements (we provide a smaller peer file):

```powershell
python -m pip install -r requirements-win.txt
```

5) If builds still fail

- Install Microsoft C++ Build Tools: https://visualstudio.microsoft.com/visual-cpp-build-tools/
- Or use Conda / Miniconda (recommended for Windows):

```powershell
# install miniconda from https://docs.conda.io/en/latest/miniconda.html
conda create -n medcost python=3.8
conda activate medcost
conda install numpy scipy scikit-learn pandas
pip install -r requirements.txt
```

6) Final checks

```powershell
python -c "import flask; print(flask.__version__)"
# run the app
python app.py
```

If you want, you can run `setup.ps1` in an activated venv to run the recommended steps automatically.
