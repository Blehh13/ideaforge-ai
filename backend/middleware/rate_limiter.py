from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from fastapi import Request
import os
from dotenv import load_dotenv

load_dotenv()

# Rate limiter configuration
limiter = Limiter(
    key_func=get_remote_address,
    default_limits=[f"{os.getenv('RATE_LIMIT_PER_MINUTE', '60')}/minute"],
    storage_uri=os.getenv("REDIS_URL", "redis://localhost:6379/0"),
)

# Custom rate limits for different endpoints
def get_ml_rate_limit():
    """Get rate limit for ML endpoints (more restrictive)."""
    return f"{os.getenv('ML_RATE_LIMIT_PER_MINUTE', '10')}/minute"

def get_auth_rate_limit():
    """Get rate limit for authentication endpoints."""
    return "5/minute"

def get_standard_rate_limit():
    """Get standard rate limit."""
    return f"{os.getenv('RATE_LIMIT_PER_MINUTE', '60')}/minute"
