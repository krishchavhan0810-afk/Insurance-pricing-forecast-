from flask import Flask, request, jsonify, url_for, redirect, render_template
import os
import logging
import joblib
from functools import lru_cache
from typing import Tuple, Dict
import numpy as np
import sys


def _configure_logging():
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')


def create_app(test_config=None):
    _configure_logging()
    app = Flask(__name__, template_folder='./templates', static_folder='./static')

    # Load model with fallback locations to be resilient during refactors
    MODEL_FILENAME = os.environ.get('MODEL_PATH', 'models/rf_tuned.pkl')
    if not os.path.exists(MODEL_FILENAME):
        # fallback to root file for projects that don't have a models/ folder
        alt = 'rf_tuned.pkl'
        if os.path.exists(alt):
            MODEL_FILENAME = alt
        else:
            logging.error('Model not found in %s or %s', MODEL_FILENAME, alt)
            MODEL_FILENAME = None

    model = None
    model_error = None
    if MODEL_FILENAME:
        try:
            model = joblib.load(MODEL_FILENAME)
            logging.info('Loaded model from %s', MODEL_FILENAME)
        except Exception as e:
            model_error = str(e)
            logging.exception('Could not load model: %s', MODEL_FILENAME)
            model = None

    # Optionally auto-train the model on startup if allowed by environment
    if model is None and os.environ.get('AUTO_TRAIN', '').lower() in ('1', 'true', 'yes'):
        try:
            logging.info('AUTO_TRAIN enabled; training new model now...')
            # Import here to avoid adding training deps to quick import path
            from train_model import train_and_save
            train_and_save()
            model = joblib.load(MODEL_FILENAME if os.path.exists(MODEL_FILENAME) else 'models/rf_tuned.pkl')
            logging.info('Model trained and loaded successfully')
            model_error = None
        except Exception as e:
            model_error = f'Auto-train failed: {e}'
            logging.exception('Auto-train failed')

    @app.route('/')
    def index():
        return render_template('home.html')

    @app.route('/health', methods=['GET'])
    def health():
        rv = {'status': 'ok', 'model_loaded': model is not None}
        if model_error:
            rv['model_error'] = model_error
        return jsonify(rv)

    import pandas as pd

    @lru_cache(maxsize=128)
    def _predict_cached(features_tuple: Tuple[float, ...]) -> float:
        '''A small cached wrapper for model prediction.'''
        # Create a DataFrame with the correct column ordering used in training
        # Training order: age, sex, bmi, children, smoker, region
        df = pd.DataFrame([{
            'age': features_tuple[0],
            'sex': features_tuple[1],
            'bmi': features_tuple[2],
            'children': features_tuple[3],
            'smoker': features_tuple[4],
            'region': features_tuple[5]
        }])
        return float(model.predict(df)[0])

    def _validate_features(features: Dict[str, str]):
        '''Parse and validate the expected feature names/types. Returns an ordered list matching model columns.'''
        expected = ['age', 'Gender', 'bmi', 'children', 'smoker', 'region']
        for key in expected:
            if key not in features:
                raise ValueError(f'Missing feature {key}')

        vals = {}
        # Age
        try:
            vals['age'] = int(features['age'])
        except Exception:
            raise ValueError('Invalid age')
        # Gender -> sex mapping (model expects sex/0-male/1-female)
        try:
            vals['sex'] = int(features['Gender'])
        except Exception:
            raise ValueError('Invalid Gender/sex (0 or 1)')
        # BMI
        try:
            vals['bmi'] = float(features['bmi'])
        except Exception:
            raise ValueError('Invalid bmi')
        # childrens
        try:
            vals['children'] = int(features['children'])
        except Exception:
            raise ValueError('Invalid children')
        # smoker
        try:
            vals['smoker'] = int(features['smoker'])
        except Exception:
            raise ValueError('Invalid smoker')
        # region mapping: numeric codes -> dataset string values
        region_map = {
            0: 'northwest',
            1: 'northeast',
            2: 'southeast',
            3: 'southwest'
        }
        try:
            r = int(features['region'])
            if r not in region_map:
                raise ValueError('Invalid region code')
            vals['region'] = region_map[r]
        except Exception:
            raise ValueError('Invalid region')

        # Return an ordered list (age, sex, bmi, children, smoker, region)
        return [vals['age'], vals['sex'], vals['bmi'], vals['children'], vals['smoker'], vals['region']]

    @app.route('/predict', methods=['POST'])
    def predict_form():
        if model is None:
            return render_template('op.html', pred='Model not loaded, please check server logs!')
        try:
            features = {k: v for k, v in request.form.items()} if request.form else {}
            validated = _validate_features(features)
            pred = _predict_cached(tuple(validated))
            if pred < 0:
                raise ValueError('Negative prediction')
            return render_template('op.html', pred=f'Expected amount is {pred:.3f}')
        except Exception as e:
            logging.exception('Prediction using form failed')
            return render_template('op.html', pred=f'Error: {e}')

    @app.route('/api/predict', methods=['POST'])
    def predict_api():
        '''JSON API for predictions. Accepts application/json with keys: age, Gender, bmi, children, smoker, region.'''
        if model is None:
            return jsonify({'error': 'Model not loaded'}), 503

        try:
            data = request.get_json(force=True)
            if not isinstance(data, dict):
                raise ValueError('JSON object expected')
            validated = _validate_features(data)
            pred = _predict_cached(tuple(validated))
            return jsonify({'prediction': round(pred, 3), 'inputs': data})
        except Exception as e:
            logging.exception('Prediction using API failed')
            return jsonify({'error': str(e)}), 400

    return app


if __name__ == '__main__':
    # Support a quick CLI to retrain the model if needed: `python app.py --train`
    if '--train' in sys.argv or os.environ.get('TRAIN_MODEL', '').lower() in ('1', 'true', 'yes'):
        from train_model import train_and_save
        print('Training model...')
        train_and_save()
        print('Training complete. Start the server normally with `python app.py`.')
        sys.exit(0)

    app = create_app()
    # Use the environment configuration to control debug mode
    debug = os.environ.get('FLASK_DEBUG', 'false').lower() in ('1', 'true', 'yes')
    app.run(debug=debug, host='0.0.0.0')