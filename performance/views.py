import joblib
import numpy as np
import os
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import render

# Load the trained model once at startup (much faster!)
MODEL_PATH = os.path.join(os.path.dirname(__file__), 'model.pkl')

# Cache the model at module level to avoid reloading on every request
_cached_model = None

def get_model():
    """Load and cache the model"""
    global _cached_model
    if _cached_model is None:
        if os.path.exists(MODEL_PATH):
            _cached_model = joblib.load(MODEL_PATH)
    return _cached_model


@api_view(['POST'])
def predict_performance(request):
    """
    API endpoint to predict student performance index
    
    Expected JSON payload:
    {
        "hours_studied": int,
        "previous_scores": int,
        "extracurricular": bool,
        "sleep_hours": int,
        "sample_papers": int
    }
    
    Returns:
    {
        "predicted_performance_index": float
    }
    """
    try:
        # Get the cached model
        model = get_model()
        
        if model is None:
            return Response(
                {"error": "Model not trained yet. Please train the model first."},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
        
        # Extract features from request
        data = request.data
        
        # Validate required fields
        required_fields = ['hours_studied', 'previous_scores', 'extracurricular', 
                          'sleep_hours', 'sample_papers']
        for field in required_fields:
            if field not in data:
                return Response(
                    {"error": f"Missing required field: {field}"},
                    status=status.HTTP_400_BAD_REQUEST
                )
        
        # Extract and validate values
        hours_studied = data['hours_studied']
        previous_scores = data['previous_scores']
        sleep_hours = data['sleep_hours']
        sample_papers = data['sample_papers']
        extracurricular = data['extracurricular']
        
        # Validation rules with realistic ranges
        validation_errors = []
        
        # Hours studied: 0-12 hours per day (realistic max study time)
        if not isinstance(hours_studied, (int, float)) or hours_studied < 0 or hours_studied > 12:
            validation_errors.append("hours_studied must be between 0 and 12 hours per day")
        
        # Sleep hours: 4-12 hours (minimum healthy sleep to maximum)
        if not isinstance(sleep_hours, (int, float)) or sleep_hours < 4 or sleep_hours > 12:
            validation_errors.append("sleep_hours must be between 4 and 12 hours")
        
        # Previous scores: 0-100 (percentage scale)
        if not isinstance(previous_scores, (int, float)) or previous_scores < 0 or previous_scores > 100:
            validation_errors.append("previous_scores must be between 0 and 100")
        
        # Sample papers: 0-20 (realistic number of practice papers)
        if not isinstance(sample_papers, (int, float)) or sample_papers < 0 or sample_papers > 20:
            validation_errors.append("sample_papers must be between 0 and 20")
        
        # Extracurricular must be boolean
        if not isinstance(extracurricular, bool):
            validation_errors.append("extracurricular must be true or false")
        
        # Combined validation: study + sleep cannot exceed 24 hours
        if isinstance(hours_studied, (int, float)) and isinstance(sleep_hours, (int, float)):
            if hours_studied + sleep_hours > 24:
                validation_errors.append(
                    f"Invalid combination: hours_studied ({hours_studied}) + sleep_hours ({sleep_hours}) = {hours_studied + sleep_hours} exceeds 24 hours in a day"
                )
        
        # Return all validation errors if any
        if validation_errors:
            return Response(
                {"errors": validation_errors},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Prepare features array
        features = np.array([[
            data['hours_studied'],
            data['previous_scores'],
            1 if data['extracurricular'] else 0,
            data['sleep_hours'],
            data['sample_papers'],
        ]])
        
        # Make prediction
        prediction = model.predict(features)[0]
        
        return Response({
            'predicted_performance_index': round(float(prediction), 2)
        })
    
    except Exception as e:
        return Response(
            {"error": str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


def home(request):
    """Render the main prediction UI page"""
    return render(request, 'index.html')

