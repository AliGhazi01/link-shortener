import boto3

# 1. Connect to our local Docker DynamoDB container
# We explicitly pass endpoint_url because we are running it locally on port 8000
dynamodb = boto3.resource(
    'dynamodb',
    endpoint_url='http://localhost:8000',
    region_name='eu-west-1',
    aws_access_key_id='dummy',
    aws_secret_access_key='dummy'
)

def create_links_table():
    try:
        print("Creating 'Links' table in DynamoDB Local...")
        
        # 2. Define the table structure
        table = dynamodb.create_table(
            TableName='Links',
            # Define the schema for the Partition Key
            KeySchema=[
                {
                    'AttributeName': 'short_id',
                    'KeyType': 'HASH'  # 'HASH' means Partition Key
                }
            ],
            # Define the data type for the Partition Key
            AttributeDefinitions=[
                {
                    'AttributeName': 'short_id',
                    'AttributeType': 'S'  # 'S' means String
                }
            ],
            # ProvisionedThroughput is required, but ignored by DynamoDB Local
            ProvisionedThroughput={
                'ReadCapacityUnits': 5,
                'WriteCapacityUnits': 5
            }
        )
        
        # Wait until the table exists before moving on
        table.meta.client.get_waiter('table_exists').wait(TableName='Links')
        print("Table 'Links' successfully created!")
        
        # 3. Enable Time to Live (TTL) on the table
        client = boto3.client(
            'dynamodb',
            endpoint_url='http://localhost:8000',
            region_name='eu-west-1',
            aws_access_key_id='dummy', 
            aws_secret_access_key='dummy'
            )
        
        client.update_time_to_live(
            TableName='Links',
            TimeToLiveSpecification={
                'Enabled': True,
                'AttributeName': 'expires_at' # DynamoDB will watch this column to delete old rows
            }
        )
        print("TTL enabled on attribute 'expires_at'!")

    except Exception as e:
        print(f"Error creating table: {e}")

if __name__ == '__main__':
    create_links_table()