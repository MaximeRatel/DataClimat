import requests

r = requests.get('https://public-api.meteofrance.fr/public/DPPaquetObs/v1/liste-stations', auth=('user', 'pass'))