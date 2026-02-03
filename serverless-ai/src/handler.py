"""
AWS Lambda Handler for Serverless AI Inference
"""

import json
import numpy as np
import base64
import logging

logger = logging.getLogger()
logger.setLevel(logging.INFO)


def lambda_handler(event, context):
    """
    Lambda function for AI model inference
    
    Expects event with:
    {
        "input_data": [list of features]
    }
    """
    try:
        # Parse input
        body = json.loads(event.get('body', '{}'))
        input_data = body.get('input_data', [])
        
        # Convert to numpy array
        X = np.array(input_data).reshape(1, -1)
        
        # Simulate model inference
        # In production, load your TFLite model here
        prediction = float(np.random.random())
        
        # Return prediction
        response = {
            'statusCode': 200,
            'body': json.dumps({
                'prediction': prediction,
                'confidence': 0.95,
                'model_version': '1.0.0'
            })
        }
        
        logger.info(f"Prediction: {prediction}")
        return response
        
    except Exception as e:
        logger.error(f"Error: {str(e)}")
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }


if __name__ == "__main__":
    # Test locally
    test_event = {
        'body': json.dumps({
            'input_data': [1.0, 2.0, 3.0, 4.0]
        })
    }
    
    result = lambda_handler(test_event, None)
    print(json.dumps(json.loads(result['body']), indent=2))
