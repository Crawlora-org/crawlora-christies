"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class ChristiesClient(CrawloraClient):
    """Synchronous Christie’s API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-christies-python/0.1.0')
        super().__init__(*args, **kwargs)

    def artist(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('christies-artist', params, response_type=response_type, timeout=timeout, headers=headers)

    def artist_lots(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('christies-artist-lots', params, response_type=response_type, timeout=timeout, headers=headers)

    def artists(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('christies-artists', params, response_type=response_type, timeout=timeout, headers=headers)

    def auction(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('christies-auction', params, response_type=response_type, timeout=timeout, headers=headers)

    def auction_lots(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('christies-auction-lots', params, response_type=response_type, timeout=timeout, headers=headers)

    def auction_results(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('christies-auction-results', params, response_type=response_type, timeout=timeout, headers=headers)

    def calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('christies-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    def department(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('christies-department', params, response_type=response_type, timeout=timeout, headers=headers)

    def departments(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('christies-departments', params, response_type=response_type, timeout=timeout, headers=headers)

    def lot(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('christies-lot', params, response_type=response_type, timeout=timeout, headers=headers)

    def online_lot(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('christies-online-lot', params, response_type=response_type, timeout=timeout, headers=headers)

    def online_lots(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('christies-online-lots', params, response_type=response_type, timeout=timeout, headers=headers)

    def online_sale(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('christies-online-sale', params, response_type=response_type, timeout=timeout, headers=headers)

    def private_exhibition(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('christies-private-exhibition', params, response_type=response_type, timeout=timeout, headers=headers)

    def private_sales(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('christies-private-sales', params, response_type=response_type, timeout=timeout, headers=headers)

    def results(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('christies-results', params, response_type=response_type, timeout=timeout, headers=headers)

    def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('christies-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def search_auctions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('christies-search-auctions', params, response_type=response_type, timeout=timeout, headers=headers)

    def specialist(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('christies-specialist', params, response_type=response_type, timeout=timeout, headers=headers)

    def specialists(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('christies-specialists', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncChristiesClient(AsyncCrawloraClient):
    """Asynchronous Christie’s API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-christies-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def artist(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('christies-artist', params, response_type=response_type, timeout=timeout, headers=headers)

    async def artist_lots(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('christies-artist-lots', params, response_type=response_type, timeout=timeout, headers=headers)

    async def artists(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('christies-artists', params, response_type=response_type, timeout=timeout, headers=headers)

    async def auction(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('christies-auction', params, response_type=response_type, timeout=timeout, headers=headers)

    async def auction_lots(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('christies-auction-lots', params, response_type=response_type, timeout=timeout, headers=headers)

    async def auction_results(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('christies-auction-results', params, response_type=response_type, timeout=timeout, headers=headers)

    async def calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('christies-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    async def department(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('christies-department', params, response_type=response_type, timeout=timeout, headers=headers)

    async def departments(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('christies-departments', params, response_type=response_type, timeout=timeout, headers=headers)

    async def lot(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('christies-lot', params, response_type=response_type, timeout=timeout, headers=headers)

    async def online_lot(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('christies-online-lot', params, response_type=response_type, timeout=timeout, headers=headers)

    async def online_lots(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('christies-online-lots', params, response_type=response_type, timeout=timeout, headers=headers)

    async def online_sale(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('christies-online-sale', params, response_type=response_type, timeout=timeout, headers=headers)

    async def private_exhibition(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('christies-private-exhibition', params, response_type=response_type, timeout=timeout, headers=headers)

    async def private_sales(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('christies-private-sales', params, response_type=response_type, timeout=timeout, headers=headers)

    async def results(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('christies-results', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('christies-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search_auctions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('christies-search-auctions', params, response_type=response_type, timeout=timeout, headers=headers)

    async def specialist(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('christies-specialist', params, response_type=response_type, timeout=timeout, headers=headers)

    async def specialists(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('christies-specialists', params, response_type=response_type, timeout=timeout, headers=headers)
