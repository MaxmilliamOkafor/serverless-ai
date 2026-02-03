import pytest
import json
from src.handler import lambda_handler

def test_lambda_handler():
    event = {
        'body': json.dumps({
            'input_data': [1.0, 2.0, 3.0, 4.0]
        })
    }
    
    response = lambda_handler(event, None)
    assert response['statusCode'] == 200
    
    body = json.loads(response['body'])
    assert 'prediction' in body
