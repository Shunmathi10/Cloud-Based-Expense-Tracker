
import json
import uuid
import boto3
from decimal import Decimal

# Connect to DynamoDB
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('ExpensesTable')


# Convert Decimal values into JSON-compatible numbers
def decimal_default(obj):
    if isinstance(obj, Decimal):
        return float(obj)
    raise TypeError("Type not serializable")


def lambda_handler(event, context):

    try:
        # Get HTTP method
        method = event['requestContext']['http']['method']

        # POST: Add a new expense
        if method == 'POST':

            body = event.get('body')

            if isinstance(body, str):
                body = json.loads(body)

            if not isinstance(body, dict):
                return {
                    'statusCode': 400,
                    'headers': {
                        'Access-Control-Allow-Origin': '*'
                    },
                    'body': json.dumps({
                        'message': 'Invalid request body'
                    })
                }

            # Get expense details
            amount = body.get('amount')
            category = body.get('category')
            date = body.get('date')

            # Validate input
            if amount is None or not category or not date:
                return {
                    'statusCode': 400,
                    'headers': {
                        'Access-Control-Allow-Origin': '*'
                    },
                    'body': json.dumps({
                        'message': 'Please provide amount, category and date'
                    })
                }

            try:
                amount = Decimal(str(amount))

                if not amount.is_finite() or amount <= 0:
                    raise ValueError("Invalid amount")

            except Exception:
                return {
                    'statusCode': 400,
                    'headers': {
                        'Access-Control-Allow-Origin': '*'
                    },
                    'body': json.dumps({
                        'message': 'Amount must be a positive number'
                    })
                }

            # Create expense record
            expense = {
                'expenseId': str(uuid.uuid4()),
                'amount': amount,
                'category': str(category),
                'date': str(date)
            }

            # Save expense in DynamoDB
            table.put_item(Item=expense)

            return {
                'statusCode': 200,
                'headers': {
                    'Access-Control-Allow-Origin': '*',
                    'Content-Type': 'application/json'
                },
                'body': json.dumps({
                    'message': 'Expense added successfully'
                })
            }

        # GET: Retrieve all expenses
        elif method == 'GET':

            response = table.scan()
            items = response.get('Items', [])

            # Handle DynamoDB pagination
            while 'LastEvaluatedKey' in response:
                response = table.scan(
                    ExclusiveStartKey=response['LastEvaluatedKey']
                )
                items.extend(response.get('Items', []))

            return {
                'statusCode': 200,
                'headers': {
                    'Access-Control-Allow-Origin': '*',
                    'Content-Type': 'application/json'
                },
                'body': json.dumps(
                    items,
                    default=decimal_default
                )
            }

        # Unsupported HTTP method
        else:
            return {
                'statusCode': 405,
                'headers': {
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps({
                    'message': 'Method not allowed'
                })
            }

    except Exception as e:

        print("Error:", str(e))

        return {
            'statusCode': 500,
            'headers': {
                'Access-Control-Allow-Origin': '*',
                'Content-Type': 'application/json'
            },
            'body': json.dumps({
                'message': 'Internal server error'
            })
        }
