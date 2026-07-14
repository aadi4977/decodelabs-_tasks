import json

def lambda_handler(event, context):
    try:
        # Step A: Extract the two numbers from the incoming event
        num1 = event.get('num1')
        num2 = event.get('num2')

        # Step B: Validate that both values were actually provided
        if num1 is None or num2 is None:
            return {
                "statusCode": 400,
                "body": json.dumps({"error": "Both num1 and num2 are required"})
            }

        # Step C: Convert to numbers (handles cases where input arrives as strings)
        num1 = float(num1)
        num2 = float(num2)

        # Step D: Perform the calculation
        total = num1 + num2

        # Step E: Return a clean, structured JSON response
        return {
            "statusCode": 200,
            "body": json.dumps({"Sum": total})
        }

    except (ValueError, TypeError):
        # Step F: Catch cases where inputs aren't valid numbers
        return {
            "statusCode": 400,
            "body": json.dumps({"error": "num1 and num2 must be valid numbers"})
        }
