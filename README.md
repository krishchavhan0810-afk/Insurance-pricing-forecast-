<h1 align="center">Medical Insurance Cost Prediction</h1>

<div align= "center">
  <h4>Medical Insurance Cost Prediction using Random Forest Regressor.</h4><br>
  <img src="https://github.com/SahilChachra/Medical-Cost-Prediction/blob/master/sampleImages/doc.gif">
</div>

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;

## :innocent: Motivation

To predict things have been never so easy. I used to wonder how Insurance amount is charged normally. So, in the mean time I came across this dataset and thought of working on it! Using this I wanted to know how few features determine our insurance amount! 
 
## :hourglass: Some Screenshots

![](https://github.com/SahilChachra/Medical-Cost-Prediction/blob/master/sampleImages/Cor.png)

![](https://github.com/SahilChachra/Medical-Cost-Prediction/blob/master/sampleImages/AgevsCharges.png)

![](https://github.com/SahilChachra/Medical-Cost-Prediction/blob/master/sampleImages/deployments.png)

## :star: Features
<ol>
    <li>Exploring the dataset</li>
    <li>Converting Categorical values to Numerical</li>
    <li>Plotting Heatmap to see dependency of Dependent valeu on Independent features</li>
    <li>Data Visualization (Plots of feature vs feature)</li>
    <li>Plotting Skew and Kurtosis</li>
    <li>Data Preparation</li>
    <li>Prediction using Linear Regression</li>
    <li>Prediction using SVR</li>
    <li>Prediction using Ridge Regressor</li>
    <li>Prediction using Random Forest Regressor</li>
    <li>Performing Hyper tuning for above mentioned models</li>
    <li>Plotting Graph for all Models to compare performance</li>
    <li>Preparing model for deployment</li>
    <li>Deployed model using Flask</li>
</ol>

## :key: Results

####  Model gave 86% accuracy for Medical Insurance Amount Prediction using <code>Random Forest Regressor</code>


## :file_folder: Dataset
The dataset used can be downloaded here (Kaggle) - [Click to Download](https://www.kaggle.com/mirichoi0218/insurance)

## 🚀 What's improved

- Modernized `app.py` with a JSON API (`/api/predict`), health-check (`/health`), input validation, and caching of recent predictions.
- Added a `train_model.py` script to train and save a pipeline (preprocessing + RandomForest) into `models/rf_tuned.pkl`.
- Added a `Dockerfile` for easy containerized deployment and a `run.ps1` helper to run locally on Windows.
- Created basic tests under `tests/` using `pytest` for the core API endpoints.

## ⚡ Quickstart

1. Create a virtual environment and install dependencies (Windows PowerShell):

```powershell
python -m venv .venv; .\.venv\Scripts\Activate; python -m pip install -r requirements.txt
```

2. (Optional) Retrain the model with your dataset (saves to `models/rf_tuned.pkl`):

```powershell
python train_model.py
```

3. Run development server locally:

```powershell
Set-Item Env:FLASK_DEBUG 1; Set-Item Env:MODEL_PATH 'models/rf_tuned.pkl'; python app.py
```

4. Use the API:

```bash
curl -X POST http://localhost:5000/api/predict \ 
  -H 'Content-Type: application/json' \ 
  -d '{"age":29,"Gender":1,"bmi":27.9,"children":0,"smoker":0,"region":2}'
  ```

  Notes on fields:
  - Gender: 0 = male, 1 = female
  - smoker: 0 = no, 1 = yes
  - region: 0 = northwest, 1 = northeast, 2 = southeast, 3 = southwest

```

Or use the web UI at `http://localhost:5000/`.

### Troubleshooting: old pickled model can't be loaded

If you see an error like "ModuleNotFoundError: No module named 'sklearn.ensemble.forest'" when starting the app, that means the repo's `rf_tuned.pkl` was pickled with an older scikit-learn version.

To fix it, retrain a compatible model and save it as `models/rf_tuned.pkl`:

```powershell
python train_model.py
# or
python app.py --train
```

Then restart the app and check `/health`:

```powershell
curl http://localhost:5000/health
```

If `model_loaded` is `false` and `model_error` is present, paste that error here and I'll help.


## 📦 Docker

Build and run image (Linux/Mac/WSL):

```bash
docker build -t medical-insurance-prediction .
docker run -p 5000:5000 medical-insurance-prediction
```

## 🧪 Tests

Run the minimal pytest suite:

```bash
pip install pytest
pytest -q
```


## :heart: Owner
Made with :heart:&nbsp;  by [Sahil Chachra](https://github.com/SahilChachra)

## :eyes: License
MIT © [Sahil Chachra](https://github.com/SahilChachra/Medical-Cost-Prediction/blob/master/LICENSE)
