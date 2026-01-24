import joblib
import numpy as np
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
import os

# Load the trained model (will be available after training)
MODEL_PATH = os.path.join(os.path.dirname(__file__), 'model.pkl')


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
        # Check if model exists
        if not os.path.exists(MODEL_PATH):
            return Response(
                {"error": "Model not trained yet. Please train the model first."},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
        
        # Load the model
        model = joblib.load(MODEL_PATH)
        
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
