<#
Windows setup helper: upgrade pip, install binary wheels first, then install remaining requirements.
Run in an activated virtual environment: .\setup.ps1
#>
Write-Output "Python: $(python --version)"

Write-Output 'Upgrading pip, setuptools and wheel...'
python -m pip install --upgrade pip setuptools wheel

Write-Output 'Installing essential binary packages first (numpy, scipy, scikit-learn, pandas)...'
# Prefer binary wheels where possible to avoid building from source
python -m pip install --upgrade --prefer-binary numpy scipy scikit-learn pandas

Write-Output 'Installing remaining requirements from requirements-win.txt (Windows friendly minimal file)...'
python -m pip install -r requirements-win.txt

Write-Output "If any package fails to build (errors about 'building wheel' or missing compilers), you can:
  - Install Microsoft Build Tools (C++). See: https://visualstudio.microsoft.com/visual-cpp-build-tools/
  - Or use Miniconda: https://docs.conda.io/en/latest/miniconda.html and run 'conda install scikit-learn pandas numpy'
  - Or run 'python -m pip install --prefer-binary <package>' for the failing package.
"

Write-Output 'Setup finished. Try: python app.py'
