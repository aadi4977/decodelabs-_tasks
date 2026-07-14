# Project 4: The Serverless Logic

**Cloud Computing Internship — DecodeLabs**
**Batch 2026 | Optional Mastery Milestone**

## Scenario

The company wanted a simple "Cost Calculator" API. Running a traditional server 24/7 for such a lightweight, occasional calculation is wasteful — you pay for idle compute time even when nobody is using the service. The goal was to build a solution that only runs (and only costs money) when actively triggered.

## Objective

- Deploy a functional Cost Calculator API backend
- Use a serverless approach — no provisioning or managing infrastructure
- Tool: AWS Lambda
- Language: Python

## How It Works

The Lambda function (`code/lambda_function.py`) accepts an event payload containing two numbers, validates the input, calculates their sum, and returns a JSON response.

**Input example:**
```json
{"num1": 15, "num2": 25}
```

**Output example:**
```json
{"statusCode": 200, "body": "{\"Sum\": 40.0}"}
```

The function also handles edge cases:
- Missing input (`num1` or `num2` not provided) → returns a 400 error
- Invalid input (non-numeric values) → returns a 400 error

## Testing

Three test events were created and run in the AWS Lambda console:

| Test Event | Input | Result |
|---|---|---|
| NormalCase | `{"num1": 15, "num2": 25}` | `{"Sum": 40.0}` |
| MissingInput | `{"num1": 15}` | Error: both numbers required |
| InvalidInput | `{"num1": "abc", "num2": 5}` | Error: must be valid numbers |

## Proof of Cost-Efficiency

CloudWatch logs confirm the function executes in milliseconds and is billed only for that exact execution time — not for continuous uptime:

| Run | Duration | Billed Duration |
|---|---|---|
| 1st (cold start) | 1.75 ms | 104 ms |
| 2nd | 1.56 ms | 2 ms |
| 3rd | 12.61 ms | 13 ms |
| 4th | 9.20 ms | 10 ms |

This demonstrates the core benefit of serverless computing: when the API is idle, the cost drops to exactly $0.

## Folder Structure

```
Project4-Serverless-Logic/
├── code/
│   └── lambda_function.py
├── screenshots/
│   ├── code-tab.png
│   ├── test-normalcase.png
│   ├── test-missinginput.png
│   ├── test-invalidinput.png
│   └── cloudwatch-logs.png
└── README.md
```

## Key Takeaways

- **Zero Infrastructure** — no provisioning, patching, or server management
- **Millisecond Billing** — pay only for the exact execution time
- **Auto-Scaling** — scales automatically from 1 to thousands of requests with no manual intervention
