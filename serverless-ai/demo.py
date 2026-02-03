#!/usr/bin/env python3
"""Demo: Serverless AI Handler"""

from src.handler import lambda_handler
import json

print("=" * 60)
print("SERVERLESS AI - DEMO")
print("=" * 60)

print("
1. Preparing inference request...")
test_event = {
    'body': json.dumps({
        'input_data': [1.5, 2.3, 3.1, 4.8, 5.2]
    })
}

print("
2. Calling Lambda handler...")
response = lambda_handler(test_event, None)

print("
3. Response:")
print(f"   Status Code: {response['statusCode']}")

body = json.loads(response['body'])
print(f"   Prediction: {body['prediction']:.4f}")
print(f"   Confidence: {body['confidence']:.2%}")
print(f"   Model Version: {body['model_version']}")

print("
✅ Demo complete!")
