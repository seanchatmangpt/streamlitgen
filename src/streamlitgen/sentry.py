"""Sentry configuration."""

import os
from importlib.metadata import version

import sentry_sdk


def configure_sentry() -> None:
    """Configure Sentry without requiring observability credentials."""
    environment = os.environ.get("ENVIRONMENT", "local")
    sentry_sdk.init(
        dsn=os.environ.get("SENTRY_DSN"),
        traces_sample_rate=0.1 if environment != "production" else 0.001,
        release=f"streamlitgen@{version('streamlitgen')}",
        environment=environment,
    )
