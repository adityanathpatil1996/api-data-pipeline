import requests


def get_client():

    client = requests.Session()

    client.headers.update({
        "Accept": "application/json"
    })

    return client
