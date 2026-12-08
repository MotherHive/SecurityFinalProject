import json
import logging
from datetime import datetime, timezone
from pathlib import Path


logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
logger.propagate = False

if not logger.handlers:
    logger.addHandler(logging.FileHandler(
        Path(__file__).with_name("auth.log"), encoding="utf-8", delay=True
    ))


def log_auth_event(event_type, username, source_ip, outcome):
    logger.info(json.dumps({
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "event_type": event_type,
        "username": username,
        "source_ip": source_ip,
        "outcome": outcome,
    }))


def log_login_success(username, source_ip):
    log_auth_event("login", username, source_ip, "success")


def log_login_failure(username, source_ip):
    log_auth_event("login", username, source_ip, "failure")


def log_logout(username, source_ip):
    log_auth_event("logout", username, source_ip, "success")


def log_access_denied(username, source_ip):
    log_auth_event("access", username, source_ip, "denied")
