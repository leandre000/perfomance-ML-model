# Django ML Prediction API - Student Performance

This project implements a Django REST API that predicts student performance using a machine learning model.

## Features

- **Django REST API**: Exposes endpoints for predicting student performance
- **Machine Learning**: Uses RandomForest Regressor to predict performance index
- **Database Integration**: Stores student performance data in SQLite
- **Admin Interface**: Django admin panel for data management

## Project Structure

```
student_ml/
├── manage.py
├── dataset.csv
├── student_ml/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── performance/
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── models.py
    ├── serializers.py
    ├── views.py
    ├── urls.py
    ├── tests.py
    ├── load_data.py
    ├── train_model.py
    └── model.pkl (generated after training)
```

## Setup Instructions

### 1. Create Virtual Environment

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install django djangorestframework pandas scikit-learn joblib
```

### 3. Run Migrations

```bash
cd student_ml
python manage.py makemigrations
python manage.py migrate
```

### 4. Create Superuser (Optional)

```bash
python manage.py createsuperuser
```

### 5. Load Dataset into Database

```bash
python performance/load_data.py
```

### 6. Train Machine Learning Model

```bash
python performance/train_model.py
```

This will:
- Load the dataset
- Train a RandomForest model
- Evaluate the model
- Save the model as `performance/model.pkl`

### 7. Run Development Server

```bash
python manage.py runserver
```

The API will be available at: `http://127.0.0.1:8000/`

## API Usage

### Prediction Endpoint

**URL**: `POST /api/predict/`

**Request Body**:
```json
{
  "hours_studied": 6,
  "previous_scores": 78,
  "extracurricular": true,
  "sleep_hours": 7,
  "sample_papers": 3
}
```

**Response**:
```json
{
  "predicted_performance_index": 72.45
}
```

### Example using cURL

```bash
curl -X POST http://127.0.0.1:8000/api/predict/ \
  -H "Content-Type: application/json" \
  -d '{
    "hours_studied": 6,
    "previous_scores": 78,
    "extracurricular": true,
    "sleep_hours": 7,
    "sample_papers": 3
  }'
```

### Example using Python requests

```python
import requests

url = "http://127.0.0.1:8000/api/predict/"
data = {
    "hours_studied": 6,
    "previous_scores": 78,
    "extracurricular": True,
    "sleep_hours": 7,
    "sample_papers": 3
}

response = requests.post(url, json=data)
print(response.json())
```

## Model Details

- **Algorithm**: RandomForest Regressor
- **Parameters**: 
  - n_estimators: 200
  - random_state: 42
- **Features**:
  1. Hours Studied
  2. Previous Scores
  3. Extracurricular Activities (encoded as 0/1)
  4. Sleep Hours
  5. Sample Question Papers Practiced
- **Target**: Performance Index

## Database Model

The `StudentPerformance` model stores:
- `hours_studied` (IntegerField)
- `previous_scores` (IntegerField)
- `extracurricular` (BooleanField)
- `sleep_hours` (IntegerField)
- `sample_papers` (IntegerField)
- `performance_index` (FloatField)

## Admin Interface

Access the admin panel at `http://127.0.0.1:8000/admin/` to:
- View all student performance records
- Add/edit/delete records
- Filter and search data

## Deployment Notes

For production deployment:

1. **Update Settings**:
   - Set `DEBUG = False`
   - Update `ALLOWED_HOSTS`
   - Change `SECRET_KEY`
   - Configure static files

2. **Use PostgreSQL**:
   ```python
   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.postgresql',
           'NAME': 'your_db_name',
           'USER': 'your_db_user',
           'PASSWORD': 'your_db_password',
           'HOST': 'localhost',
           'PORT': '5432',
       }
   }
   ```

3. **Secure Model Storage**:
   - Store `model.pkl` in a secure location
   - Consider using cloud storage (S3, etc.)

4. **Use Environment Variables**:
   - Store sensitive data in environment variables
   - Use `.env` files with `python-decoders`

## Testing

Run Django tests:
```bash
python manage.py test
```

## Questions & Answers

### a. What is the purpose of joblib?

**joblib** is a Python library that provides utilities for saving and loading Python objects efficiently. In the context of this project, it's specifically used for:

1. **Model Serialization**: Saving trained machine learning models to disk in a compressed format
2. **Model Deserialization**: Loading the saved model back into memory for making predictions
3. **Efficiency**: joblib is optimized for large numpy arrays, making it faster than standard Python pickle for ML models
4. **Compression**: Automatically compresses the saved files, saving disk space

In our code:
- `joblib.dump(model, 'performance/model.pkl')` - Saves the trained model
- `model = joblib.load('performance/model.pkl')` - Loads the model for predictions

### b. Mention other libraries that can achieve the same as joblib

Several alternatives exist for model serialization:

1. **pickle** (Python standard library)
   - Built into Python
   - Works for most Python objects
   - Slower for large numpy arrays
   ```python
   import pickle
   with open('model.pkl', 'wb') as f:
       pickle.dump(model, f)
   ```

2. **dill**
   - Extended version of pickle
   - Can serialize more Python object types
   - Better for complex objects
   ```python
   import dill
   dill.dump(model, open('model.pkl', 'wb'))
   ```

3. **cloudpickle**
   - Used by cloud computing frameworks
   - Better cross-platform compatibility
   - Used in Spark, Dask
   ```python
   import cloudpickle
   cloudpickle.dump(model, open('model.pkl', 'wb'))
   ```

4. **ONNX (Open Neural Network Exchange)**
   - Framework-agnostic format
   - Better for deployment across platforms
   - Optimized for inference
   ```python
   from skl2onnx import convert_sklearn
   onnx_model = convert_sklearn(model, initial_types=[('input', FloatTensorType([None, 5]))])
   ```

5. **PMML (Predictive Model Markup Language)**
   - XML-based format
   - Platform-independent
   - Good for enterprise deployments
   ```python
   from sklearn2pmml import sklearn2pmml
   sklearn2pmml(model, 'model.pmml')
   ```

6. **SavedModel (TensorFlow)**
   - For TensorFlow/Keras models
   - Includes model architecture and weights
   ```python
   model.save('model_dir')
   ```

7. **torch.save() (PyTorch)**
   - For PyTorch models
   ```python
   import torch
   torch.save(model.state_dict(), 'model.pth')
   ```

**Recommendation**: For scikit-learn models, **joblib** is the recommended choice due to its efficiency with numpy arrays and scikit-learn's native support for it.

## License

MIT License
