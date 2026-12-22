from dotenv import load_dotenv
import os

load_dotenv()

class Config:
    class Redis:
        hostname = os.getenv('REDIS_HOSTNAME')
        port = int(os.getenv('REDIS_PORT'))
        key = os.getenv('REDIS_KEY')
        ssl = os.getenv('REDIS_SSL')

    class Solitu:
        analyzer_url = os.getenv('SOLITU_ANALYZER_URL')
        anonymizer_url = os.getenv('SOLITU_ANONYMIZER_URL')

config = Config()
