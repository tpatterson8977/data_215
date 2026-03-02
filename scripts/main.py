"""
script title: main.py
author: tasha patterson
last updated: 2/27/26

This script runs the full pipeline for ****
"""

#Import Packages
import pandas as pd
import sqlite3
import boto3
import sqlalchemy
from io import StringIO
import config
import os

#Select data from .db file (history)
conn = sqlite3.connect(r"C:\Users\tasha\OneDrive\DATA215\Notebooks\history_db.db")
history_df = pd.read_sql_query("SELECT * FROM history_data", conn)

from config import aws_access_key, aws_secret_key, aws_bucket,region

#Import achievements.csv file from our class S3 bucket
s3_client = boto3.client('s3', aws_access_key_id = aws_access_key, aws_secret_access_key = aws_secret_key, region_name = region)
obj = s3_client.get_object(Bucket = aws_bucket, Key = 'gaming_data/achievements.csv')

data = obj['Body'].read().decode('utf-8')

#achievements
achievements_df = pd.read_csv(StringIO(data))

#Build Connections to query data
s3_client = config.create_client('s3')
sql_conn = config.create_db_conn('gaming_db')

from config import sql_user, sql_pwd

conn = sqlalchemy.create_engine(
f"mssql+pyodbc://{sql_user}:{sql_pwd}@"
"svc-data215.database.windows.net:1433/svc_sql_db" 
"?driver=ODBC+Driver+18+for+SQL+Server"
"&Encrypt=yes"
"&TrustServerCertificate=yes")

#Games query
games_query= """
SELECT *
FROM games
"""

#Pull games data
games_df = pd.read_sql(games_query, conn)

#Players query
players_query= """
SELECT *
FROM players
"""

#Pull players data
players_df = pd.read_sql(players_query, conn)

#Merge all
gaming_df = players_df.merge(history_df, on="playerid") \
                      .merge(achievements_df, on="achievementid") \
                      .merge(games_df, on="gameid")

print(gaming_df.head())