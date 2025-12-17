import os
import boto3
import json
from dotenv import load_dotenv

load_dotenv()

# Criar o cliente SNS
sns_client = boto3.client('sns', os.getenv("AWS_DEFAULT_REGION"))

# Criar a mensagem JSON
message = {
    "nome": "Matheus Ramos",
    "aula": "Aula 14 - AWS SNS"
}

# Publicar a mensagem no tópico SNS
response = sns_client.publish(
    TopicArn='arn:aws:sns:us-east-1:081374579048:firstTopicAwsMSR',
    Message=json.dumps(message)
)

print(response)