#Import Packages
import boto3
import os
import sqlalchemy
from io import StringIO

#Set Creds

aws_access_key = os.environ.get('AWS_ACCESS_KEY')
aws_secret_key = os.environ.get('AWS_SECRET_KEY')
aws_bucket = os.environ.get('AWS_BUCKET')
region = 'us-east-2'

#SQL server creds
sql_user = os.environ.get('SQL_USER')
sql_pwd = os.environ.get('SQL_PWD')

def create_db_conn(database_name):
    if database_name == 'azure':
        conn = sqlalchemy.create_engine(
f"mssql+pyodbc://{sql_user}:{sql_pwd}@"
"svc-data215.database.windows.net:1433/svc_sql_db"
"?driver=ODBC+Driver+18+for+SQL+Server"
"&Encrypt=yes"
"&TrustServerCertificate=no"
"&Connection+Timeout=30")
        return conn

#Create Client
def create_client(aws_service):
    s3_client = boto3.client(aws_service, aws_access_key_id = aws_access_key, aws_secret_access_key = aws_secret_key, region_name = region)
    return s3_client

#Create AWS resource
def create_resource(aws_service):
    s3_resource = boto3.resource(aws_service, aws_access_key_id = aws_access_key, aws_secret_access_key = aws_secret_key, region_name = region)
    return s3_resource

#Get object from AWS
def get_obj(client, key):
    #Read data
    obj = client.get_object(Bucket = aws_bucket, Key = 'key')
    data = obj['Body'].read().decode('utf-8')
    return data

#Put object into AWS
def put_obj(resource, key, data):
    csv_buffer = StringIO()
    filename = key
    data.to_csv(csv_buffer, index = False)
    resource.Object(aws_bucket, filename).put(Body= csv_buffer.getvalue())
    return
    
# Insert df into SQL
def df_sql_insert(table, conn, df):
    df.to_sql(table, conn, if_exists= 'replace', index = False)
    return

#Create sqlite db
#conn = sqlite3.connect('gaming_db.db')