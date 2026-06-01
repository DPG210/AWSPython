import json
import urllib.parse
import boto3
import pandas as pd
#libreria para graficar
import matplotlib.pyplot as plt
#almacenar el grafico
from io import StringIO, BytesIO

print('Loading function')
#creamos el cliente de S3
s3 = boto3.client('s3')
#Nombre de nuestro bucket
bucket_name = 'bucket-got-dpg'

def lambda_handler(event, context):
    
    bucket = event['Records'][0]['s3']['bucket']['name']
    key = urllib.parse.unquote_plus(event['Records'][0]['s3']['object']['key'], encoding='utf-8')
    response = s3.get_object(Bucket=bucket, Key=key)
    url =f"https://{bucket_name}.s3.us-east-1.amazonaws.com/{key}"
    #Creamos un Dataframe
    df = pd.read_csv(url)
    print("Leyendo file " + key)
    df_killer= df.groupby("killer")['death_no'].agg(['count'])
    #Dibujamos los 5 primeros asesinos
    print(df_killer.head())
    df_primeros = df_killer.head(10)
    #Dibujamos los 10 primeros asesinos
    data = df_primeros.groupby('killer').sum()
    #Generamos un nuevo grafico
    plt.cla()
    plt.clf()
    #Necesitamos una nueva imagen de Bytes para el grafico
    img_data = BytesIO()
    #Generamos el grafico a partir de los datos
    plt.pie(x=data['count'], labels=data.index)
    print("Generando grafico...")
    #Guardamos el grafico en la imagen de Bytes (img_data)
    plt.savefig(img_data, format='png')
    img_data.seek(0)
    #almacenamos el grafico en S3
    image_name = key + ".png"
    #recuperamos el recurso nuevo para subirlo
    bucket = boto3.resource('s3').Bucket(bucket_name)
    bucket.put_object(Key=image_name, Body=img_data, ContentType='image/png')
    print("Tenemos imagen!!!")
    print("ContentType: " + response['ContentType'])
    return response['ContentType']    
    
