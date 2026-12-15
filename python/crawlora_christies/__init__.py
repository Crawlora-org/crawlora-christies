"""Typed Christie’s client for the Crawlora hosted API."""

from .platform import ChristiesClient, AsyncChristiesClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = ChristiesClient
AsyncClient = AsyncChristiesClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Christie’s'
PLATFORM = 'christies'
CONTRACT_REVISION = 'sha256:33a30385ec975f9401826c9bb08a59e8885ef7ccd3d3b0ba76092ba6c1e8dc28'

__all__ = [
    "ChristiesClient", "AsyncChristiesClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
