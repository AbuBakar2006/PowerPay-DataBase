import os
from dotenv import load_dotenv

# Load .env file for local development
load_dotenv()

db_config = {
    "host": os.environ.get("DB_HOST", "localhost"),
    "user": os.environ.get("DB_USER", "root"),
    "password": os.environ.get("DB_PASSWORD", "MySQL Password"),
    "database": os.environ.get("DB_NAME", "UTILITY_BILLING_MANAGEMENT_SYSTEM"),
    "port": int(os.environ.get("DB_PORT", 3306))
}

# TiDB Serverless and other cloud MySQL hosts require SSL.
# Render (Ubuntu) provides system CA certificates at this path.
if os.environ.get("DB_HOST"):
    db_config["ssl_ca"] = os.environ.get("DB_SSL_CA", "/etc/ssl/certs/ca-certificates.crt")


