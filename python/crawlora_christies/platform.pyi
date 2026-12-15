from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelChristiesSpecialistsResponseDoc = TypedDict('ModelChristiesSpecialistsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChristiesSpecialistsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelChristiesSpecialistsResponse = TypedDict('ModelChristiesSpecialistsResponse', {
    'count': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
}, total=False)

ModelChristiesSpecialistResponseDoc = TypedDict('ModelChristiesSpecialistResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChristiesSpecialistResponse],
    'msg': NotRequired[str],
}, total=False)

ModelChristiesSpecialistResponse = TypedDict('ModelChristiesSpecialistResponse', {
    'data': NotRequired[dict[str, Any]],
    'item_id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelChristiesSaleSearchResponseDoc = TypedDict('ModelChristiesSaleSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChristiesSaleSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelChristiesSaleSearchResponse = TypedDict('ModelChristiesSaleSearchResponse', {
    'availability': NotRequired[str],
    'data': NotRequired[dict[str, Any]],
    'keyword': NotRequired[str],
    'page': NotRequired[int],
    'sale_count': NotRequired[int],
    'total_pages': NotRequired[int],
}, total=False)

ModelChristiesSearchResponseDoc = TypedDict('ModelChristiesSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChristiesSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelChristiesSearchResponse = TypedDict('ModelChristiesSearchResponse', {
    'availability': NotRequired[str],
    'data': NotRequired[dict[str, Any]],
    'keyword': NotRequired[str],
    'lot_count': NotRequired[int],
    'page': NotRequired[int],
    'total_hits': NotRequired[int],
    'total_pages': NotRequired[int],
}, total=False)

ModelChristiesCalendarResponseDoc = TypedDict('ModelChristiesCalendarResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChristiesCalendarResponse],
    'msg': NotRequired[str],
}, total=False)

ModelChristiesCalendarResponse = TypedDict('ModelChristiesCalendarResponse', {
    'available_months': NotRequired[list[dict[str, Any]]],
    'closed_result_months': NotRequired[list[dict[str, Any]]],
    'description': NotRequired[str],
    'events': NotRequired[list[ModelChristiesCalendarEvent]],
    'filters': NotRequired[dict[str, Any]],
    'language': NotRequired[str],
    'loaded_month_ids': NotRequired[list[str]],
    'loaded_result_count': NotRequired[int],
    'result_count': NotRequired[int],
    'result_months': NotRequired[list[dict[str, Any]]],
    'route_state': NotRequired[dict[str, Any]],
    'series_options': NotRequired[list[dict[str, Any]]],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelChristiesCalendarEvent = TypedDict('ModelChristiesCalendarEvent', {
    'card': NotRequired[dict[str, Any]],
    'categories': NotRequired[list[dict[str, Any]]],
    'date_label': NotRequired[str],
    'department': NotRequired[str],
    'end_date': NotRequired[str],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'in_progress': NotRequired[bool],
    'item': NotRequired[dict[str, Any]],
    'kind': NotRequired[str],
    'location': NotRequired[str],
    'locations': NotRequired[list[dict[str, Any]]],
    'product_flag': NotRequired[str],
    'sale_id': NotRequired[str],
    'sale_number': NotRequired[str],
    'sale_room_code': NotRequired[str],
    'sale_total': NotRequired[str],
    'sale_type': NotRequired[str],
    'sale_type_label': NotRequired[str],
    'start_date': NotRequired[str],
    'status': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'viewing_times': NotRequired[list[dict[str, Any]]],
}, total=False)

ModelChristiesPrivateSalesResponseDoc = TypedDict('ModelChristiesPrivateSalesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChristiesPrivateSalesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelChristiesPrivateSalesResponse = TypedDict('ModelChristiesPrivateSalesResponse', {
    'count': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'language': NotRequired[str],
    'section': NotRequired[str],
}, total=False)

ModelChristiesPageResponseDoc = TypedDict('ModelChristiesPageResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChristiesPage],
    'msg': NotRequired[str],
}, total=False)

ModelChristiesPage = TypedDict('ModelChristiesPage', {
    'canonical': NotRequired[str],
    'components': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'sections': NotRequired[list[ModelChristiesSection]],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelChristiesSection = TypedDict('ModelChristiesSection', {
    'html': NotRequired[str],
    'text': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelChristiesOnlinePageDoc = TypedDict('ModelChristiesOnlinePageDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChristiesOnlinePage],
    'msg': NotRequired[str],
}, total=False)

ModelChristiesOnlinePage = TypedDict('ModelChristiesOnlinePage', {
    'bri_data_model': NotRequired[dict[str, Any]],
    'canonical': NotRequired[str],
    'components': NotRequired[dict[str, Any]],
    'description': NotRequired[str],
    'id': NotRequired[str],
    'item_id': NotRequired[int],
    'language': NotRequired[str],
    'linked_data': NotRequired[list[dict[str, Any]]],
    'lot_number': NotRequired[str],
    'online_sale_id': NotRequired[int],
    'sale_number': NotRequired[str],
    'sections': NotRequired[list[ModelChristiesSection]],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelChristiesOnlineLotsResponseDoc = TypedDict('ModelChristiesOnlineLotsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChristiesOnlineLotsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelChristiesOnlineLotsResponse = TypedDict('ModelChristiesOnlineLotsResponse', {
    'data': NotRequired[dict[str, Any]],
    'lot_count': NotRequired[int],
    'online_sale_id': NotRequired[str],
    'page': NotRequired[int],
    'total_hits': NotRequired[int],
}, total=False)

ModelChristiesDepartmentsResponseDoc = TypedDict('ModelChristiesDepartmentsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChristiesDepartmentsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelChristiesDepartmentsResponse = TypedDict('ModelChristiesDepartmentsResponse', {
    'count': NotRequired[int],
    'departments': NotRequired[list[ModelChristiesDepartment]],
    'description': NotRequired[str],
    'groups': NotRequired[list[str]],
    'language': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelChristiesDepartment = TypedDict('ModelChristiesDepartment', {
    'group': NotRequired[str],
    'group_id': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelChristiesDepartmentResponseDoc = TypedDict('ModelChristiesDepartmentResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChristiesDepartmentResponse],
    'msg': NotRequired[str],
}, total=False)

ModelChristiesDepartmentResponse = TypedDict('ModelChristiesDepartmentResponse', {
    'blocks': NotRequired[dict[str, Any]],
    'canonical': NotRequired[str],
    'component_props': NotRequired[dict[str, Any]],
    'components': NotRequired[list[ModelChristiesComponent]],
    'description': NotRequired[str],
    'fields': NotRequired[dict[str, Any]],
    'language': NotRequired[str],
    'slug': NotRequired[str],
    'template': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelChristiesComponent = TypedDict('ModelChristiesComponent', {
    'components': NotRequired[list[ModelChristiesComponent]],
    'data_source': NotRequired[str],
    'fields': NotRequired[dict[str, Any]],
    'name': NotRequired[str],
    'params': NotRequired[dict[str, Any]],
    'uid': NotRequired[str],
}, total=False)

ModelChristiesResultsResponseDoc = TypedDict('ModelChristiesResultsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChristiesResultsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelChristiesResultsResponse = TypedDict('ModelChristiesResultsResponse', {
    'data': NotRequired[dict[str, Any]],
    'event_count': NotRequired[int],
    'language': NotRequired[str],
    'month': NotRequired[int],
    'year': NotRequired[int],
}, total=False)

ModelChristiesLotsResponseDoc = TypedDict('ModelChristiesLotsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChristiesLotsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelChristiesLotsResponse = TypedDict('ModelChristiesLotsResponse', {
    'data': NotRequired[dict[str, Any]],
    'lot_count': NotRequired[int],
    'page': NotRequired[int],
    'sale_id': NotRequired[str],
    'total_hits': NotRequired[int],
}, total=False)

ModelChristiesArtistsResponseDoc = TypedDict('ModelChristiesArtistsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChristiesArtistsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelChristiesArtistsResponse = TypedDict('ModelChristiesArtistsResponse', {
    'artists': NotRequired[list[ModelChristiesArtist]],
    'count': NotRequired[int],
    'heading': NotRequired[str],
    'language': NotRequired[str],
    'letters': NotRequired[list[str]],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelChristiesArtist = TypedDict('ModelChristiesArtist', {
    'letter': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelChristiesArtistLotsResponseDoc = TypedDict('ModelChristiesArtistLotsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChristiesArtistLotsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelChristiesArtistLotsResponse = TypedDict('ModelChristiesArtistLotsResponse', {
    'availability': NotRequired[str],
    'data': NotRequired[dict[str, Any]],
    'lot_count': NotRequired[int],
    'offset': NotRequired[int],
    'page_id': NotRequired[str],
    'total_hits': NotRequired[int],
    'total_pages': NotRequired[int],
}, total=False)

ModelChristiesArtistResponseDoc = TypedDict('ModelChristiesArtistResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChristiesArtistResponse],
    'msg': NotRequired[str],
}, total=False)

ModelChristiesArtistResponse = TypedDict('ModelChristiesArtistResponse', {
    'biography_html': NotRequired[str],
    'biography_text': NotRequired[str],
    'canonical': NotRequired[str],
    'components': NotRequired[dict[str, Any]],
    'datasource_id': NotRequired[str],
    'description': NotRequired[str],
    'language': NotRequired[str],
    'lot_count': NotRequired[int],
    'name': NotRequired[str],
    'page_id': NotRequired[str],
    'slug': NotRequired[str],
    'title': NotRequired[str],
    'total_lots': NotRequired[int],
    'total_pages': NotRequired[int],
    'url': NotRequired[str],
}, total=False)

ChristiesArtistResponse = ModelChristiesArtistResponseDoc
ChristiesArtistParams = TypedDict('ChristiesArtistParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesArtistLotsResponse = ModelChristiesArtistLotsResponseDoc
ChristiesArtistLotsParams = TypedDict('ChristiesArtistLotsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'page_id': Required[str],
    'datasource_id': NotRequired[str],
    'availability': NotRequired[Literal['all', 'upcoming', 'past']],
    'sort_by': NotRequired[Literal['relevance', 'alllots_asc', 'alllots_desc']],
    'keyword': NotRequired[str],
    'filter_ids': NotRequired[str],
    'estimate_low': NotRequired[str],
    'estimate_high': NotRequired[str],
    'offset': NotRequired[int],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesArtistsResponse = ModelChristiesArtistsResponseDoc
ChristiesArtistsParams = TypedDict('ChristiesArtistsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesAuctionResponse = ModelChristiesPageResponseDoc
ChristiesAuctionParams = TypedDict('ChristiesAuctionParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sale_id': Required[str],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesAuctionLotsResponse = ModelChristiesLotsResponseDoc
ChristiesAuctionLotsParams = TypedDict('ChristiesAuctionLotsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sale_id': Required[str],
    'sale_number': Required[str],
    'sale_room_code': Required[str],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt', 'ja', 'ko']],
    'page': NotRequired[int],
    'sort_by': NotRequired[Literal['lotnumber', 'highestimate_asc', 'highestimate_desc']],
    'search_phrase': NotRequired[str],
    'filter_ids': NotRequired[str],
    'estimate_low': NotRequired[str],
    'estimate_high': NotRequired[str],
    'load_all': NotRequired[bool],
}, total=False)

ChristiesAuctionResultsResponse = ModelChristiesResultsResponseDoc
ChristiesAuctionResultsParams = TypedDict('ChristiesAuctionResultsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt', 'ja', 'ko']],
    'month': NotRequired[int],
    'year': NotRequired[int],
}, total=False)

ChristiesCalendarResponse = ModelChristiesCalendarResponseDoc
ChristiesCalendarParams = TypedDict('ChristiesCalendarParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
    'year': NotRequired[int],
    'month': NotRequired[int],
    'type': NotRequired[Literal['live', 'onlineOnly']],
    'location': NotRequired[str],
    'category': NotRequired[str],
    'exhibitions_and_events': NotRequired[Literal['sellingExhibition', 'specialExhibition', 'learningAndLectures', 'highlightsTour', 'specialEvent']],
    'series': NotRequired[str],
    'keyword': NotRequired[str],
}, total=False)

ChristiesDepartmentResponse = ModelChristiesDepartmentResponseDoc
ChristiesDepartmentParams = TypedDict('ChristiesDepartmentParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesDepartmentsResponse = ModelChristiesDepartmentsResponseDoc
ChristiesDepartmentsParams = TypedDict('ChristiesDepartmentsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesLotResponse = ModelChristiesPageResponseDoc
ChristiesLotParams = TypedDict('ChristiesLotParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'lot_id': Required[str],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesOnlineLotResponse = ModelChristiesOnlinePageDoc
ChristiesOnlineLotParams = TypedDict('ChristiesOnlineLotParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'item_id': Required[str],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesOnlineLotsResponse = ModelChristiesOnlineLotsResponseDoc
ChristiesOnlineLotsParams = TypedDict('ChristiesOnlineLotsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'online_sale_id': Required[str],
    'page': NotRequired[int],
    'sort_by': NotRequired[Literal['LotNumber', 'CurrentBidLowToHigh', 'CurrentBidHighToLow', 'EstimateLowToHigh', 'EstimateHighToLow', 'StartingBidLowToHigh', 'StartingBidHighToLow']],
    'search_phrase': NotRequired[str],
    'filter_ids': NotRequired[str],
    'estimate_low': NotRequired[str],
    'estimate_high': NotRequired[str],
    'price_low': NotRequired[str],
    'price_high': NotRequired[str],
}, total=False)

ChristiesOnlineSaleResponse = ModelChristiesOnlinePageDoc
ChristiesOnlineSaleParams = TypedDict('ChristiesOnlineSaleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sale_id': NotRequired[str],
    'sale_number': NotRequired[str],
    'online_sale_id': NotRequired[str],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesPrivateExhibitionResponse = ModelChristiesPageResponseDoc
ChristiesPrivateExhibitionParams = TypedDict('ChristiesPrivateExhibitionParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'exhibition_id': Required[str],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesPrivateSalesResponse = ModelChristiesPrivateSalesResponseDoc
ChristiesPrivateSalesParams = TypedDict('ChristiesPrivateSalesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'section': NotRequired[Literal['exhibitions', 'categories']],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesResultsResponse = ModelChristiesCalendarResponseDoc
ChristiesResultsParams = TypedDict('ChristiesResultsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
    'year': NotRequired[int],
    'month': NotRequired[int],
    'type': NotRequired[Literal['live', 'onlineOnly']],
    'location': NotRequired[str],
    'category': NotRequired[str],
    'keyword': NotRequired[str],
}, total=False)

ChristiesSearchResponse = ModelChristiesSearchResponseDoc
ChristiesSearchParams = TypedDict('ChristiesSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'keyword': NotRequired[str],
    'availability': NotRequired[Literal['sold', 'available']],
    'sort_by': NotRequired[Literal['relevance', 'date', 'realized_asc', 'realized_desc', 'estimate_asc', 'estimate_desc']],
    'filter_ids': NotRequired[str],
    'estimate_low': NotRequired[str],
    'estimate_high': NotRequired[str],
    'page': NotRequired[int],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesSearchAuctionsResponse = ModelChristiesSaleSearchResponseDoc
ChristiesSearchAuctionsParams = TypedDict('ChristiesSearchAuctionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'keyword': NotRequired[str],
    'availability': NotRequired[Literal['past', 'upcoming']],
    'event_type': NotRequired[Literal['Live', 'Online']],
    'category': NotRequired[str],
    'location': NotRequired[str],
    'year': NotRequired[str],
    'sort_by': NotRequired[Literal['end_date_desc', 'end_date_asc']],
    'page': NotRequired[int],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesSpecialistResponse = ModelChristiesSpecialistResponseDoc
ChristiesSpecialistParams = TypedDict('ChristiesSpecialistParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'item_id': Required[str],
}, total=False)

ChristiesSpecialistsResponse = ModelChristiesSpecialistsResponseDoc
ChristiesSpecialistsParams = TypedDict('ChristiesSpecialistsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

class ChristiesGroup:
    @overload
    def artist(self, **params: Unpack[ChristiesArtistStreamParams]) -> BinaryIO: ...
    @overload
    def artist(self, **params: Unpack[ChristiesArtistTextResponseParams]) -> str: ...
    @overload
    def artist(self, **params: Unpack[ChristiesArtistDefaultParams]) -> ChristiesArtistResponse: ...
    @overload
    def artist_lots(self, **params: Unpack[ChristiesArtistLotsStreamParams]) -> BinaryIO: ...
    @overload
    def artist_lots(self, **params: Unpack[ChristiesArtistLotsTextResponseParams]) -> str: ...
    @overload
    def artist_lots(self, **params: Unpack[ChristiesArtistLotsDefaultParams]) -> ChristiesArtistLotsResponse: ...
    @overload
    def artists(self, **params: Unpack[ChristiesArtistsStreamParams]) -> BinaryIO: ...
    @overload
    def artists(self, **params: Unpack[ChristiesArtistsTextResponseParams]) -> str: ...
    @overload
    def artists(self, **params: Unpack[ChristiesArtistsDefaultParams]) -> ChristiesArtistsResponse: ...
    @overload
    def auction(self, **params: Unpack[ChristiesAuctionStreamParams]) -> BinaryIO: ...
    @overload
    def auction(self, **params: Unpack[ChristiesAuctionTextResponseParams]) -> str: ...
    @overload
    def auction(self, **params: Unpack[ChristiesAuctionDefaultParams]) -> ChristiesAuctionResponse: ...
    @overload
    def auction_lots(self, **params: Unpack[ChristiesAuctionLotsStreamParams]) -> BinaryIO: ...
    @overload
    def auction_lots(self, **params: Unpack[ChristiesAuctionLotsTextResponseParams]) -> str: ...
    @overload
    def auction_lots(self, **params: Unpack[ChristiesAuctionLotsDefaultParams]) -> ChristiesAuctionLotsResponse: ...
    @overload
    def auction_results(self, **params: Unpack[ChristiesAuctionResultsStreamParams]) -> BinaryIO: ...
    @overload
    def auction_results(self, **params: Unpack[ChristiesAuctionResultsTextResponseParams]) -> str: ...
    @overload
    def auction_results(self, **params: Unpack[ChristiesAuctionResultsDefaultParams]) -> ChristiesAuctionResultsResponse: ...
    @overload
    def calendar(self, **params: Unpack[ChristiesCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def calendar(self, **params: Unpack[ChristiesCalendarTextResponseParams]) -> str: ...
    @overload
    def calendar(self, **params: Unpack[ChristiesCalendarDefaultParams]) -> ChristiesCalendarResponse: ...
    @overload
    def department(self, **params: Unpack[ChristiesDepartmentStreamParams]) -> BinaryIO: ...
    @overload
    def department(self, **params: Unpack[ChristiesDepartmentTextResponseParams]) -> str: ...
    @overload
    def department(self, **params: Unpack[ChristiesDepartmentDefaultParams]) -> ChristiesDepartmentResponse: ...
    @overload
    def departments(self, **params: Unpack[ChristiesDepartmentsStreamParams]) -> BinaryIO: ...
    @overload
    def departments(self, **params: Unpack[ChristiesDepartmentsTextResponseParams]) -> str: ...
    @overload
    def departments(self, **params: Unpack[ChristiesDepartmentsDefaultParams]) -> ChristiesDepartmentsResponse: ...
    @overload
    def lot(self, **params: Unpack[ChristiesLotStreamParams]) -> BinaryIO: ...
    @overload
    def lot(self, **params: Unpack[ChristiesLotTextResponseParams]) -> str: ...
    @overload
    def lot(self, **params: Unpack[ChristiesLotDefaultParams]) -> ChristiesLotResponse: ...
    @overload
    def online_lot(self, **params: Unpack[ChristiesOnlineLotStreamParams]) -> BinaryIO: ...
    @overload
    def online_lot(self, **params: Unpack[ChristiesOnlineLotTextResponseParams]) -> str: ...
    @overload
    def online_lot(self, **params: Unpack[ChristiesOnlineLotDefaultParams]) -> ChristiesOnlineLotResponse: ...
    @overload
    def online_lots(self, **params: Unpack[ChristiesOnlineLotsStreamParams]) -> BinaryIO: ...
    @overload
    def online_lots(self, **params: Unpack[ChristiesOnlineLotsTextResponseParams]) -> str: ...
    @overload
    def online_lots(self, **params: Unpack[ChristiesOnlineLotsDefaultParams]) -> ChristiesOnlineLotsResponse: ...
    @overload
    def online_sale(self, **params: Unpack[ChristiesOnlineSaleStreamParams]) -> BinaryIO: ...
    @overload
    def online_sale(self, **params: Unpack[ChristiesOnlineSaleTextResponseParams]) -> str: ...
    @overload
    def online_sale(self, **params: Unpack[ChristiesOnlineSaleDefaultParams]) -> ChristiesOnlineSaleResponse: ...
    @overload
    def private_exhibition(self, **params: Unpack[ChristiesPrivateExhibitionStreamParams]) -> BinaryIO: ...
    @overload
    def private_exhibition(self, **params: Unpack[ChristiesPrivateExhibitionTextResponseParams]) -> str: ...
    @overload
    def private_exhibition(self, **params: Unpack[ChristiesPrivateExhibitionDefaultParams]) -> ChristiesPrivateExhibitionResponse: ...
    @overload
    def private_sales(self, **params: Unpack[ChristiesPrivateSalesStreamParams]) -> BinaryIO: ...
    @overload
    def private_sales(self, **params: Unpack[ChristiesPrivateSalesTextResponseParams]) -> str: ...
    @overload
    def private_sales(self, **params: Unpack[ChristiesPrivateSalesDefaultParams]) -> ChristiesPrivateSalesResponse: ...
    @overload
    def results(self, **params: Unpack[ChristiesResultsStreamParams]) -> BinaryIO: ...
    @overload
    def results(self, **params: Unpack[ChristiesResultsTextResponseParams]) -> str: ...
    @overload
    def results(self, **params: Unpack[ChristiesResultsDefaultParams]) -> ChristiesResultsResponse: ...
    @overload
    def search(self, **params: Unpack[ChristiesSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[ChristiesSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[ChristiesSearchDefaultParams]) -> ChristiesSearchResponse: ...
    @overload
    def search_auctions(self, **params: Unpack[ChristiesSearchAuctionsStreamParams]) -> BinaryIO: ...
    @overload
    def search_auctions(self, **params: Unpack[ChristiesSearchAuctionsTextResponseParams]) -> str: ...
    @overload
    def search_auctions(self, **params: Unpack[ChristiesSearchAuctionsDefaultParams]) -> ChristiesSearchAuctionsResponse: ...
    @overload
    def specialist(self, **params: Unpack[ChristiesSpecialistStreamParams]) -> BinaryIO: ...
    @overload
    def specialist(self, **params: Unpack[ChristiesSpecialistTextResponseParams]) -> str: ...
    @overload
    def specialist(self, **params: Unpack[ChristiesSpecialistDefaultParams]) -> ChristiesSpecialistResponse: ...
    @overload
    def specialists(self, **params: Unpack[ChristiesSpecialistsStreamParams]) -> BinaryIO: ...
    @overload
    def specialists(self, **params: Unpack[ChristiesSpecialistsTextResponseParams]) -> str: ...
    @overload
    def specialists(self, **params: Unpack[ChristiesSpecialistsDefaultParams]) -> ChristiesSpecialistsResponse: ...

OperationId = Literal[
    'christies-artist',
    'christies-artist-lots',
    'christies-artists',
    'christies-auction',
    'christies-auction-lots',
    'christies-auction-results',
    'christies-calendar',
    'christies-department',
    'christies-departments',
    'christies-lot',
    'christies-online-lot',
    'christies-online-lots',
    'christies-online-sale',
    'christies-private-exhibition',
    'christies-private-sales',
    'christies-results',
    'christies-search',
    'christies-search-auctions',
    'christies-specialist',
    'christies-specialists',
]

class CrawloraClient:
    christies: ChristiesGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['christies-artist'],
        params: ChristiesArtistParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesArtistResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['christies-artist-lots'],
        params: ChristiesArtistLotsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesArtistLotsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['christies-artists'],
        params: ChristiesArtistsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesArtistsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['christies-auction'],
        params: ChristiesAuctionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesAuctionResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['christies-auction-lots'],
        params: ChristiesAuctionLotsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesAuctionLotsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['christies-auction-results'],
        params: ChristiesAuctionResultsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesAuctionResultsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['christies-calendar'],
        params: ChristiesCalendarParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesCalendarResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['christies-department'],
        params: ChristiesDepartmentParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesDepartmentResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['christies-departments'],
        params: ChristiesDepartmentsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesDepartmentsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['christies-lot'],
        params: ChristiesLotParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesLotResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['christies-online-lot'],
        params: ChristiesOnlineLotParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesOnlineLotResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['christies-online-lots'],
        params: ChristiesOnlineLotsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesOnlineLotsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['christies-online-sale'],
        params: ChristiesOnlineSaleParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesOnlineSaleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['christies-private-exhibition'],
        params: ChristiesPrivateExhibitionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesPrivateExhibitionResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['christies-private-sales'],
        params: ChristiesPrivateSalesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesPrivateSalesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['christies-results'],
        params: ChristiesResultsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesResultsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['christies-search'],
        params: ChristiesSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['christies-search-auctions'],
        params: ChristiesSearchAuctionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesSearchAuctionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['christies-specialist'],
        params: ChristiesSpecialistParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesSpecialistResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['christies-specialists'],
        params: ChristiesSpecialistsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesSpecialistsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['christies-artist'],
        params: ChristiesArtistParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesArtistResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['christies-artist-lots'],
        params: ChristiesArtistLotsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesArtistLotsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['christies-artists'],
        params: ChristiesArtistsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesArtistsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['christies-auction'],
        params: ChristiesAuctionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesAuctionResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['christies-auction-lots'],
        params: ChristiesAuctionLotsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesAuctionLotsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['christies-auction-results'],
        params: ChristiesAuctionResultsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesAuctionResultsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['christies-calendar'],
        params: ChristiesCalendarParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesCalendarResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['christies-department'],
        params: ChristiesDepartmentParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesDepartmentResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['christies-departments'],
        params: ChristiesDepartmentsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesDepartmentsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['christies-lot'],
        params: ChristiesLotParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesLotResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['christies-online-lot'],
        params: ChristiesOnlineLotParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesOnlineLotResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['christies-online-lots'],
        params: ChristiesOnlineLotsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesOnlineLotsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['christies-online-sale'],
        params: ChristiesOnlineSaleParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesOnlineSaleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['christies-private-exhibition'],
        params: ChristiesPrivateExhibitionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesPrivateExhibitionResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['christies-private-sales'],
        params: ChristiesPrivateSalesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesPrivateSalesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['christies-results'],
        params: ChristiesResultsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesResultsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['christies-search'],
        params: ChristiesSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['christies-search-auctions'],
        params: ChristiesSearchAuctionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesSearchAuctionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['christies-specialist'],
        params: ChristiesSpecialistParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesSpecialistResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['christies-specialists'],
        params: ChristiesSpecialistsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChristiesSpecialistsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class ChristiesClient(CrawloraClient):
    def __enter__(self) -> ChristiesClient: ...
    @overload
    def artist(self, **params: Unpack[ChristiesArtistStreamParams]) -> BinaryIO: ...
    @overload
    def artist(self, **params: Unpack[ChristiesArtistTextResponseParams]) -> str: ...
    @overload
    def artist(self, **params: Unpack[ChristiesArtistDefaultParams]) -> ChristiesArtistResponse: ...
    @overload
    def artist_lots(self, **params: Unpack[ChristiesArtistLotsStreamParams]) -> BinaryIO: ...
    @overload
    def artist_lots(self, **params: Unpack[ChristiesArtistLotsTextResponseParams]) -> str: ...
    @overload
    def artist_lots(self, **params: Unpack[ChristiesArtistLotsDefaultParams]) -> ChristiesArtistLotsResponse: ...
    @overload
    def artists(self, **params: Unpack[ChristiesArtistsStreamParams]) -> BinaryIO: ...
    @overload
    def artists(self, **params: Unpack[ChristiesArtistsTextResponseParams]) -> str: ...
    @overload
    def artists(self, **params: Unpack[ChristiesArtistsDefaultParams]) -> ChristiesArtistsResponse: ...
    @overload
    def auction(self, **params: Unpack[ChristiesAuctionStreamParams]) -> BinaryIO: ...
    @overload
    def auction(self, **params: Unpack[ChristiesAuctionTextResponseParams]) -> str: ...
    @overload
    def auction(self, **params: Unpack[ChristiesAuctionDefaultParams]) -> ChristiesAuctionResponse: ...
    @overload
    def auction_lots(self, **params: Unpack[ChristiesAuctionLotsStreamParams]) -> BinaryIO: ...
    @overload
    def auction_lots(self, **params: Unpack[ChristiesAuctionLotsTextResponseParams]) -> str: ...
    @overload
    def auction_lots(self, **params: Unpack[ChristiesAuctionLotsDefaultParams]) -> ChristiesAuctionLotsResponse: ...
    @overload
    def auction_results(self, **params: Unpack[ChristiesAuctionResultsStreamParams]) -> BinaryIO: ...
    @overload
    def auction_results(self, **params: Unpack[ChristiesAuctionResultsTextResponseParams]) -> str: ...
    @overload
    def auction_results(self, **params: Unpack[ChristiesAuctionResultsDefaultParams]) -> ChristiesAuctionResultsResponse: ...
    @overload
    def calendar(self, **params: Unpack[ChristiesCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def calendar(self, **params: Unpack[ChristiesCalendarTextResponseParams]) -> str: ...
    @overload
    def calendar(self, **params: Unpack[ChristiesCalendarDefaultParams]) -> ChristiesCalendarResponse: ...
    @overload
    def department(self, **params: Unpack[ChristiesDepartmentStreamParams]) -> BinaryIO: ...
    @overload
    def department(self, **params: Unpack[ChristiesDepartmentTextResponseParams]) -> str: ...
    @overload
    def department(self, **params: Unpack[ChristiesDepartmentDefaultParams]) -> ChristiesDepartmentResponse: ...
    @overload
    def departments(self, **params: Unpack[ChristiesDepartmentsStreamParams]) -> BinaryIO: ...
    @overload
    def departments(self, **params: Unpack[ChristiesDepartmentsTextResponseParams]) -> str: ...
    @overload
    def departments(self, **params: Unpack[ChristiesDepartmentsDefaultParams]) -> ChristiesDepartmentsResponse: ...
    @overload
    def lot(self, **params: Unpack[ChristiesLotStreamParams]) -> BinaryIO: ...
    @overload
    def lot(self, **params: Unpack[ChristiesLotTextResponseParams]) -> str: ...
    @overload
    def lot(self, **params: Unpack[ChristiesLotDefaultParams]) -> ChristiesLotResponse: ...
    @overload
    def online_lot(self, **params: Unpack[ChristiesOnlineLotStreamParams]) -> BinaryIO: ...
    @overload
    def online_lot(self, **params: Unpack[ChristiesOnlineLotTextResponseParams]) -> str: ...
    @overload
    def online_lot(self, **params: Unpack[ChristiesOnlineLotDefaultParams]) -> ChristiesOnlineLotResponse: ...
    @overload
    def online_lots(self, **params: Unpack[ChristiesOnlineLotsStreamParams]) -> BinaryIO: ...
    @overload
    def online_lots(self, **params: Unpack[ChristiesOnlineLotsTextResponseParams]) -> str: ...
    @overload
    def online_lots(self, **params: Unpack[ChristiesOnlineLotsDefaultParams]) -> ChristiesOnlineLotsResponse: ...
    @overload
    def online_sale(self, **params: Unpack[ChristiesOnlineSaleStreamParams]) -> BinaryIO: ...
    @overload
    def online_sale(self, **params: Unpack[ChristiesOnlineSaleTextResponseParams]) -> str: ...
    @overload
    def online_sale(self, **params: Unpack[ChristiesOnlineSaleDefaultParams]) -> ChristiesOnlineSaleResponse: ...
    @overload
    def private_exhibition(self, **params: Unpack[ChristiesPrivateExhibitionStreamParams]) -> BinaryIO: ...
    @overload
    def private_exhibition(self, **params: Unpack[ChristiesPrivateExhibitionTextResponseParams]) -> str: ...
    @overload
    def private_exhibition(self, **params: Unpack[ChristiesPrivateExhibitionDefaultParams]) -> ChristiesPrivateExhibitionResponse: ...
    @overload
    def private_sales(self, **params: Unpack[ChristiesPrivateSalesStreamParams]) -> BinaryIO: ...
    @overload
    def private_sales(self, **params: Unpack[ChristiesPrivateSalesTextResponseParams]) -> str: ...
    @overload
    def private_sales(self, **params: Unpack[ChristiesPrivateSalesDefaultParams]) -> ChristiesPrivateSalesResponse: ...
    @overload
    def results(self, **params: Unpack[ChristiesResultsStreamParams]) -> BinaryIO: ...
    @overload
    def results(self, **params: Unpack[ChristiesResultsTextResponseParams]) -> str: ...
    @overload
    def results(self, **params: Unpack[ChristiesResultsDefaultParams]) -> ChristiesResultsResponse: ...
    @overload
    def search(self, **params: Unpack[ChristiesSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[ChristiesSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[ChristiesSearchDefaultParams]) -> ChristiesSearchResponse: ...
    @overload
    def search_auctions(self, **params: Unpack[ChristiesSearchAuctionsStreamParams]) -> BinaryIO: ...
    @overload
    def search_auctions(self, **params: Unpack[ChristiesSearchAuctionsTextResponseParams]) -> str: ...
    @overload
    def search_auctions(self, **params: Unpack[ChristiesSearchAuctionsDefaultParams]) -> ChristiesSearchAuctionsResponse: ...
    @overload
    def specialist(self, **params: Unpack[ChristiesSpecialistStreamParams]) -> BinaryIO: ...
    @overload
    def specialist(self, **params: Unpack[ChristiesSpecialistTextResponseParams]) -> str: ...
    @overload
    def specialist(self, **params: Unpack[ChristiesSpecialistDefaultParams]) -> ChristiesSpecialistResponse: ...
    @overload
    def specialists(self, **params: Unpack[ChristiesSpecialistsStreamParams]) -> BinaryIO: ...
    @overload
    def specialists(self, **params: Unpack[ChristiesSpecialistsTextResponseParams]) -> str: ...
    @overload
    def specialists(self, **params: Unpack[ChristiesSpecialistsDefaultParams]) -> ChristiesSpecialistsResponse: ...

class AsyncChristiesClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncChristiesClient: ...
    christies: _AsyncChristiesGroup
    @overload
    async def artist(self, **params: Unpack[ChristiesArtistStreamParams]) -> BinaryIO: ...
    @overload
    async def artist(self, **params: Unpack[ChristiesArtistTextResponseParams]) -> str: ...
    @overload
    async def artist(self, **params: Unpack[ChristiesArtistDefaultParams]) -> ChristiesArtistResponse: ...
    @overload
    async def artist_lots(self, **params: Unpack[ChristiesArtistLotsStreamParams]) -> BinaryIO: ...
    @overload
    async def artist_lots(self, **params: Unpack[ChristiesArtistLotsTextResponseParams]) -> str: ...
    @overload
    async def artist_lots(self, **params: Unpack[ChristiesArtistLotsDefaultParams]) -> ChristiesArtistLotsResponse: ...
    @overload
    async def artists(self, **params: Unpack[ChristiesArtistsStreamParams]) -> BinaryIO: ...
    @overload
    async def artists(self, **params: Unpack[ChristiesArtistsTextResponseParams]) -> str: ...
    @overload
    async def artists(self, **params: Unpack[ChristiesArtistsDefaultParams]) -> ChristiesArtistsResponse: ...
    @overload
    async def auction(self, **params: Unpack[ChristiesAuctionStreamParams]) -> BinaryIO: ...
    @overload
    async def auction(self, **params: Unpack[ChristiesAuctionTextResponseParams]) -> str: ...
    @overload
    async def auction(self, **params: Unpack[ChristiesAuctionDefaultParams]) -> ChristiesAuctionResponse: ...
    @overload
    async def auction_lots(self, **params: Unpack[ChristiesAuctionLotsStreamParams]) -> BinaryIO: ...
    @overload
    async def auction_lots(self, **params: Unpack[ChristiesAuctionLotsTextResponseParams]) -> str: ...
    @overload
    async def auction_lots(self, **params: Unpack[ChristiesAuctionLotsDefaultParams]) -> ChristiesAuctionLotsResponse: ...
    @overload
    async def auction_results(self, **params: Unpack[ChristiesAuctionResultsStreamParams]) -> BinaryIO: ...
    @overload
    async def auction_results(self, **params: Unpack[ChristiesAuctionResultsTextResponseParams]) -> str: ...
    @overload
    async def auction_results(self, **params: Unpack[ChristiesAuctionResultsDefaultParams]) -> ChristiesAuctionResultsResponse: ...
    @overload
    async def calendar(self, **params: Unpack[ChristiesCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def calendar(self, **params: Unpack[ChristiesCalendarTextResponseParams]) -> str: ...
    @overload
    async def calendar(self, **params: Unpack[ChristiesCalendarDefaultParams]) -> ChristiesCalendarResponse: ...
    @overload
    async def department(self, **params: Unpack[ChristiesDepartmentStreamParams]) -> BinaryIO: ...
    @overload
    async def department(self, **params: Unpack[ChristiesDepartmentTextResponseParams]) -> str: ...
    @overload
    async def department(self, **params: Unpack[ChristiesDepartmentDefaultParams]) -> ChristiesDepartmentResponse: ...
    @overload
    async def departments(self, **params: Unpack[ChristiesDepartmentsStreamParams]) -> BinaryIO: ...
    @overload
    async def departments(self, **params: Unpack[ChristiesDepartmentsTextResponseParams]) -> str: ...
    @overload
    async def departments(self, **params: Unpack[ChristiesDepartmentsDefaultParams]) -> ChristiesDepartmentsResponse: ...
    @overload
    async def lot(self, **params: Unpack[ChristiesLotStreamParams]) -> BinaryIO: ...
    @overload
    async def lot(self, **params: Unpack[ChristiesLotTextResponseParams]) -> str: ...
    @overload
    async def lot(self, **params: Unpack[ChristiesLotDefaultParams]) -> ChristiesLotResponse: ...
    @overload
    async def online_lot(self, **params: Unpack[ChristiesOnlineLotStreamParams]) -> BinaryIO: ...
    @overload
    async def online_lot(self, **params: Unpack[ChristiesOnlineLotTextResponseParams]) -> str: ...
    @overload
    async def online_lot(self, **params: Unpack[ChristiesOnlineLotDefaultParams]) -> ChristiesOnlineLotResponse: ...
    @overload
    async def online_lots(self, **params: Unpack[ChristiesOnlineLotsStreamParams]) -> BinaryIO: ...
    @overload
    async def online_lots(self, **params: Unpack[ChristiesOnlineLotsTextResponseParams]) -> str: ...
    @overload
    async def online_lots(self, **params: Unpack[ChristiesOnlineLotsDefaultParams]) -> ChristiesOnlineLotsResponse: ...
    @overload
    async def online_sale(self, **params: Unpack[ChristiesOnlineSaleStreamParams]) -> BinaryIO: ...
    @overload
    async def online_sale(self, **params: Unpack[ChristiesOnlineSaleTextResponseParams]) -> str: ...
    @overload
    async def online_sale(self, **params: Unpack[ChristiesOnlineSaleDefaultParams]) -> ChristiesOnlineSaleResponse: ...
    @overload
    async def private_exhibition(self, **params: Unpack[ChristiesPrivateExhibitionStreamParams]) -> BinaryIO: ...
    @overload
    async def private_exhibition(self, **params: Unpack[ChristiesPrivateExhibitionTextResponseParams]) -> str: ...
    @overload
    async def private_exhibition(self, **params: Unpack[ChristiesPrivateExhibitionDefaultParams]) -> ChristiesPrivateExhibitionResponse: ...
    @overload
    async def private_sales(self, **params: Unpack[ChristiesPrivateSalesStreamParams]) -> BinaryIO: ...
    @overload
    async def private_sales(self, **params: Unpack[ChristiesPrivateSalesTextResponseParams]) -> str: ...
    @overload
    async def private_sales(self, **params: Unpack[ChristiesPrivateSalesDefaultParams]) -> ChristiesPrivateSalesResponse: ...
    @overload
    async def results(self, **params: Unpack[ChristiesResultsStreamParams]) -> BinaryIO: ...
    @overload
    async def results(self, **params: Unpack[ChristiesResultsTextResponseParams]) -> str: ...
    @overload
    async def results(self, **params: Unpack[ChristiesResultsDefaultParams]) -> ChristiesResultsResponse: ...
    @overload
    async def search(self, **params: Unpack[ChristiesSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[ChristiesSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[ChristiesSearchDefaultParams]) -> ChristiesSearchResponse: ...
    @overload
    async def search_auctions(self, **params: Unpack[ChristiesSearchAuctionsStreamParams]) -> BinaryIO: ...
    @overload
    async def search_auctions(self, **params: Unpack[ChristiesSearchAuctionsTextResponseParams]) -> str: ...
    @overload
    async def search_auctions(self, **params: Unpack[ChristiesSearchAuctionsDefaultParams]) -> ChristiesSearchAuctionsResponse: ...
    @overload
    async def specialist(self, **params: Unpack[ChristiesSpecialistStreamParams]) -> BinaryIO: ...
    @overload
    async def specialist(self, **params: Unpack[ChristiesSpecialistTextResponseParams]) -> str: ...
    @overload
    async def specialist(self, **params: Unpack[ChristiesSpecialistDefaultParams]) -> ChristiesSpecialistResponse: ...
    @overload
    async def specialists(self, **params: Unpack[ChristiesSpecialistsStreamParams]) -> BinaryIO: ...
    @overload
    async def specialists(self, **params: Unpack[ChristiesSpecialistsTextResponseParams]) -> str: ...
    @overload
    async def specialists(self, **params: Unpack[ChristiesSpecialistsDefaultParams]) -> ChristiesSpecialistsResponse: ...

class _AsyncChristiesGroup:
    @overload
    async def artist(self, **params: Unpack[ChristiesArtistStreamParams]) -> BinaryIO: ...
    @overload
    async def artist(self, **params: Unpack[ChristiesArtistTextResponseParams]) -> str: ...
    @overload
    async def artist(self, **params: Unpack[ChristiesArtistDefaultParams]) -> ChristiesArtistResponse: ...
    @overload
    async def artist_lots(self, **params: Unpack[ChristiesArtistLotsStreamParams]) -> BinaryIO: ...
    @overload
    async def artist_lots(self, **params: Unpack[ChristiesArtistLotsTextResponseParams]) -> str: ...
    @overload
    async def artist_lots(self, **params: Unpack[ChristiesArtistLotsDefaultParams]) -> ChristiesArtistLotsResponse: ...
    @overload
    async def artists(self, **params: Unpack[ChristiesArtistsStreamParams]) -> BinaryIO: ...
    @overload
    async def artists(self, **params: Unpack[ChristiesArtistsTextResponseParams]) -> str: ...
    @overload
    async def artists(self, **params: Unpack[ChristiesArtistsDefaultParams]) -> ChristiesArtistsResponse: ...
    @overload
    async def auction(self, **params: Unpack[ChristiesAuctionStreamParams]) -> BinaryIO: ...
    @overload
    async def auction(self, **params: Unpack[ChristiesAuctionTextResponseParams]) -> str: ...
    @overload
    async def auction(self, **params: Unpack[ChristiesAuctionDefaultParams]) -> ChristiesAuctionResponse: ...
    @overload
    async def auction_lots(self, **params: Unpack[ChristiesAuctionLotsStreamParams]) -> BinaryIO: ...
    @overload
    async def auction_lots(self, **params: Unpack[ChristiesAuctionLotsTextResponseParams]) -> str: ...
    @overload
    async def auction_lots(self, **params: Unpack[ChristiesAuctionLotsDefaultParams]) -> ChristiesAuctionLotsResponse: ...
    @overload
    async def auction_results(self, **params: Unpack[ChristiesAuctionResultsStreamParams]) -> BinaryIO: ...
    @overload
    async def auction_results(self, **params: Unpack[ChristiesAuctionResultsTextResponseParams]) -> str: ...
    @overload
    async def auction_results(self, **params: Unpack[ChristiesAuctionResultsDefaultParams]) -> ChristiesAuctionResultsResponse: ...
    @overload
    async def calendar(self, **params: Unpack[ChristiesCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def calendar(self, **params: Unpack[ChristiesCalendarTextResponseParams]) -> str: ...
    @overload
    async def calendar(self, **params: Unpack[ChristiesCalendarDefaultParams]) -> ChristiesCalendarResponse: ...
    @overload
    async def department(self, **params: Unpack[ChristiesDepartmentStreamParams]) -> BinaryIO: ...
    @overload
    async def department(self, **params: Unpack[ChristiesDepartmentTextResponseParams]) -> str: ...
    @overload
    async def department(self, **params: Unpack[ChristiesDepartmentDefaultParams]) -> ChristiesDepartmentResponse: ...
    @overload
    async def departments(self, **params: Unpack[ChristiesDepartmentsStreamParams]) -> BinaryIO: ...
    @overload
    async def departments(self, **params: Unpack[ChristiesDepartmentsTextResponseParams]) -> str: ...
    @overload
    async def departments(self, **params: Unpack[ChristiesDepartmentsDefaultParams]) -> ChristiesDepartmentsResponse: ...
    @overload
    async def lot(self, **params: Unpack[ChristiesLotStreamParams]) -> BinaryIO: ...
    @overload
    async def lot(self, **params: Unpack[ChristiesLotTextResponseParams]) -> str: ...
    @overload
    async def lot(self, **params: Unpack[ChristiesLotDefaultParams]) -> ChristiesLotResponse: ...
    @overload
    async def online_lot(self, **params: Unpack[ChristiesOnlineLotStreamParams]) -> BinaryIO: ...
    @overload
    async def online_lot(self, **params: Unpack[ChristiesOnlineLotTextResponseParams]) -> str: ...
    @overload
    async def online_lot(self, **params: Unpack[ChristiesOnlineLotDefaultParams]) -> ChristiesOnlineLotResponse: ...
    @overload
    async def online_lots(self, **params: Unpack[ChristiesOnlineLotsStreamParams]) -> BinaryIO: ...
    @overload
    async def online_lots(self, **params: Unpack[ChristiesOnlineLotsTextResponseParams]) -> str: ...
    @overload
    async def online_lots(self, **params: Unpack[ChristiesOnlineLotsDefaultParams]) -> ChristiesOnlineLotsResponse: ...
    @overload
    async def online_sale(self, **params: Unpack[ChristiesOnlineSaleStreamParams]) -> BinaryIO: ...
    @overload
    async def online_sale(self, **params: Unpack[ChristiesOnlineSaleTextResponseParams]) -> str: ...
    @overload
    async def online_sale(self, **params: Unpack[ChristiesOnlineSaleDefaultParams]) -> ChristiesOnlineSaleResponse: ...
    @overload
    async def private_exhibition(self, **params: Unpack[ChristiesPrivateExhibitionStreamParams]) -> BinaryIO: ...
    @overload
    async def private_exhibition(self, **params: Unpack[ChristiesPrivateExhibitionTextResponseParams]) -> str: ...
    @overload
    async def private_exhibition(self, **params: Unpack[ChristiesPrivateExhibitionDefaultParams]) -> ChristiesPrivateExhibitionResponse: ...
    @overload
    async def private_sales(self, **params: Unpack[ChristiesPrivateSalesStreamParams]) -> BinaryIO: ...
    @overload
    async def private_sales(self, **params: Unpack[ChristiesPrivateSalesTextResponseParams]) -> str: ...
    @overload
    async def private_sales(self, **params: Unpack[ChristiesPrivateSalesDefaultParams]) -> ChristiesPrivateSalesResponse: ...
    @overload
    async def results(self, **params: Unpack[ChristiesResultsStreamParams]) -> BinaryIO: ...
    @overload
    async def results(self, **params: Unpack[ChristiesResultsTextResponseParams]) -> str: ...
    @overload
    async def results(self, **params: Unpack[ChristiesResultsDefaultParams]) -> ChristiesResultsResponse: ...
    @overload
    async def search(self, **params: Unpack[ChristiesSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[ChristiesSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[ChristiesSearchDefaultParams]) -> ChristiesSearchResponse: ...
    @overload
    async def search_auctions(self, **params: Unpack[ChristiesSearchAuctionsStreamParams]) -> BinaryIO: ...
    @overload
    async def search_auctions(self, **params: Unpack[ChristiesSearchAuctionsTextResponseParams]) -> str: ...
    @overload
    async def search_auctions(self, **params: Unpack[ChristiesSearchAuctionsDefaultParams]) -> ChristiesSearchAuctionsResponse: ...
    @overload
    async def specialist(self, **params: Unpack[ChristiesSpecialistStreamParams]) -> BinaryIO: ...
    @overload
    async def specialist(self, **params: Unpack[ChristiesSpecialistTextResponseParams]) -> str: ...
    @overload
    async def specialist(self, **params: Unpack[ChristiesSpecialistDefaultParams]) -> ChristiesSpecialistResponse: ...
    @overload
    async def specialists(self, **params: Unpack[ChristiesSpecialistsStreamParams]) -> BinaryIO: ...
    @overload
    async def specialists(self, **params: Unpack[ChristiesSpecialistsTextResponseParams]) -> str: ...
    @overload
    async def specialists(self, **params: Unpack[ChristiesSpecialistsDefaultParams]) -> ChristiesSpecialistsResponse: ...

ChristiesArtistDefaultParams = TypedDict('ChristiesArtistDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesArtistTextResponseParams = TypedDict('ChristiesArtistTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesArtistStreamParams = TypedDict('ChristiesArtistStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesArtistLotsDefaultParams = TypedDict('ChristiesArtistLotsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'page_id': Required[str],
    'datasource_id': NotRequired[str],
    'availability': NotRequired[Literal['all', 'upcoming', 'past']],
    'sort_by': NotRequired[Literal['relevance', 'alllots_asc', 'alllots_desc']],
    'keyword': NotRequired[str],
    'filter_ids': NotRequired[str],
    'estimate_low': NotRequired[str],
    'estimate_high': NotRequired[str],
    'offset': NotRequired[int],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesArtistLotsTextResponseParams = TypedDict('ChristiesArtistLotsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'page_id': Required[str],
    'datasource_id': NotRequired[str],
    'availability': NotRequired[Literal['all', 'upcoming', 'past']],
    'sort_by': NotRequired[Literal['relevance', 'alllots_asc', 'alllots_desc']],
    'keyword': NotRequired[str],
    'filter_ids': NotRequired[str],
    'estimate_low': NotRequired[str],
    'estimate_high': NotRequired[str],
    'offset': NotRequired[int],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesArtistLotsStreamParams = TypedDict('ChristiesArtistLotsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'page_id': Required[str],
    'datasource_id': NotRequired[str],
    'availability': NotRequired[Literal['all', 'upcoming', 'past']],
    'sort_by': NotRequired[Literal['relevance', 'alllots_asc', 'alllots_desc']],
    'keyword': NotRequired[str],
    'filter_ids': NotRequired[str],
    'estimate_low': NotRequired[str],
    'estimate_high': NotRequired[str],
    'offset': NotRequired[int],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesArtistsDefaultParams = TypedDict('ChristiesArtistsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesArtistsTextResponseParams = TypedDict('ChristiesArtistsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesArtistsStreamParams = TypedDict('ChristiesArtistsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesAuctionDefaultParams = TypedDict('ChristiesAuctionDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sale_id': Required[str],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesAuctionTextResponseParams = TypedDict('ChristiesAuctionTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sale_id': Required[str],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesAuctionStreamParams = TypedDict('ChristiesAuctionStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sale_id': Required[str],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesAuctionLotsDefaultParams = TypedDict('ChristiesAuctionLotsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sale_id': Required[str],
    'sale_number': Required[str],
    'sale_room_code': Required[str],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt', 'ja', 'ko']],
    'page': NotRequired[int],
    'sort_by': NotRequired[Literal['lotnumber', 'highestimate_asc', 'highestimate_desc']],
    'search_phrase': NotRequired[str],
    'filter_ids': NotRequired[str],
    'estimate_low': NotRequired[str],
    'estimate_high': NotRequired[str],
    'load_all': NotRequired[bool],
}, total=False)

ChristiesAuctionLotsTextResponseParams = TypedDict('ChristiesAuctionLotsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sale_id': Required[str],
    'sale_number': Required[str],
    'sale_room_code': Required[str],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt', 'ja', 'ko']],
    'page': NotRequired[int],
    'sort_by': NotRequired[Literal['lotnumber', 'highestimate_asc', 'highestimate_desc']],
    'search_phrase': NotRequired[str],
    'filter_ids': NotRequired[str],
    'estimate_low': NotRequired[str],
    'estimate_high': NotRequired[str],
    'load_all': NotRequired[bool],
}, total=False)

ChristiesAuctionLotsStreamParams = TypedDict('ChristiesAuctionLotsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sale_id': Required[str],
    'sale_number': Required[str],
    'sale_room_code': Required[str],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt', 'ja', 'ko']],
    'page': NotRequired[int],
    'sort_by': NotRequired[Literal['lotnumber', 'highestimate_asc', 'highestimate_desc']],
    'search_phrase': NotRequired[str],
    'filter_ids': NotRequired[str],
    'estimate_low': NotRequired[str],
    'estimate_high': NotRequired[str],
    'load_all': NotRequired[bool],
}, total=False)

ChristiesAuctionResultsDefaultParams = TypedDict('ChristiesAuctionResultsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt', 'ja', 'ko']],
    'month': NotRequired[int],
    'year': NotRequired[int],
}, total=False)

ChristiesAuctionResultsTextResponseParams = TypedDict('ChristiesAuctionResultsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt', 'ja', 'ko']],
    'month': NotRequired[int],
    'year': NotRequired[int],
}, total=False)

ChristiesAuctionResultsStreamParams = TypedDict('ChristiesAuctionResultsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt', 'ja', 'ko']],
    'month': NotRequired[int],
    'year': NotRequired[int],
}, total=False)

ChristiesCalendarDefaultParams = TypedDict('ChristiesCalendarDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
    'year': NotRequired[int],
    'month': NotRequired[int],
    'type': NotRequired[Literal['live', 'onlineOnly']],
    'location': NotRequired[str],
    'category': NotRequired[str],
    'exhibitions_and_events': NotRequired[Literal['sellingExhibition', 'specialExhibition', 'learningAndLectures', 'highlightsTour', 'specialEvent']],
    'series': NotRequired[str],
    'keyword': NotRequired[str],
}, total=False)

ChristiesCalendarTextResponseParams = TypedDict('ChristiesCalendarTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
    'year': NotRequired[int],
    'month': NotRequired[int],
    'type': NotRequired[Literal['live', 'onlineOnly']],
    'location': NotRequired[str],
    'category': NotRequired[str],
    'exhibitions_and_events': NotRequired[Literal['sellingExhibition', 'specialExhibition', 'learningAndLectures', 'highlightsTour', 'specialEvent']],
    'series': NotRequired[str],
    'keyword': NotRequired[str],
}, total=False)

ChristiesCalendarStreamParams = TypedDict('ChristiesCalendarStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
    'year': NotRequired[int],
    'month': NotRequired[int],
    'type': NotRequired[Literal['live', 'onlineOnly']],
    'location': NotRequired[str],
    'category': NotRequired[str],
    'exhibitions_and_events': NotRequired[Literal['sellingExhibition', 'specialExhibition', 'learningAndLectures', 'highlightsTour', 'specialEvent']],
    'series': NotRequired[str],
    'keyword': NotRequired[str],
}, total=False)

ChristiesDepartmentDefaultParams = TypedDict('ChristiesDepartmentDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesDepartmentTextResponseParams = TypedDict('ChristiesDepartmentTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesDepartmentStreamParams = TypedDict('ChristiesDepartmentStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesDepartmentsDefaultParams = TypedDict('ChristiesDepartmentsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesDepartmentsTextResponseParams = TypedDict('ChristiesDepartmentsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesDepartmentsStreamParams = TypedDict('ChristiesDepartmentsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesLotDefaultParams = TypedDict('ChristiesLotDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'lot_id': Required[str],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesLotTextResponseParams = TypedDict('ChristiesLotTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'lot_id': Required[str],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesLotStreamParams = TypedDict('ChristiesLotStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'lot_id': Required[str],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesOnlineLotDefaultParams = TypedDict('ChristiesOnlineLotDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'item_id': Required[str],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesOnlineLotTextResponseParams = TypedDict('ChristiesOnlineLotTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'item_id': Required[str],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesOnlineLotStreamParams = TypedDict('ChristiesOnlineLotStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'item_id': Required[str],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesOnlineLotsDefaultParams = TypedDict('ChristiesOnlineLotsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'online_sale_id': Required[str],
    'page': NotRequired[int],
    'sort_by': NotRequired[Literal['LotNumber', 'CurrentBidLowToHigh', 'CurrentBidHighToLow', 'EstimateLowToHigh', 'EstimateHighToLow', 'StartingBidLowToHigh', 'StartingBidHighToLow']],
    'search_phrase': NotRequired[str],
    'filter_ids': NotRequired[str],
    'estimate_low': NotRequired[str],
    'estimate_high': NotRequired[str],
    'price_low': NotRequired[str],
    'price_high': NotRequired[str],
}, total=False)

ChristiesOnlineLotsTextResponseParams = TypedDict('ChristiesOnlineLotsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'online_sale_id': Required[str],
    'page': NotRequired[int],
    'sort_by': NotRequired[Literal['LotNumber', 'CurrentBidLowToHigh', 'CurrentBidHighToLow', 'EstimateLowToHigh', 'EstimateHighToLow', 'StartingBidLowToHigh', 'StartingBidHighToLow']],
    'search_phrase': NotRequired[str],
    'filter_ids': NotRequired[str],
    'estimate_low': NotRequired[str],
    'estimate_high': NotRequired[str],
    'price_low': NotRequired[str],
    'price_high': NotRequired[str],
}, total=False)

ChristiesOnlineLotsStreamParams = TypedDict('ChristiesOnlineLotsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'online_sale_id': Required[str],
    'page': NotRequired[int],
    'sort_by': NotRequired[Literal['LotNumber', 'CurrentBidLowToHigh', 'CurrentBidHighToLow', 'EstimateLowToHigh', 'EstimateHighToLow', 'StartingBidLowToHigh', 'StartingBidHighToLow']],
    'search_phrase': NotRequired[str],
    'filter_ids': NotRequired[str],
    'estimate_low': NotRequired[str],
    'estimate_high': NotRequired[str],
    'price_low': NotRequired[str],
    'price_high': NotRequired[str],
}, total=False)

ChristiesOnlineSaleDefaultParams = TypedDict('ChristiesOnlineSaleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sale_id': NotRequired[str],
    'sale_number': NotRequired[str],
    'online_sale_id': NotRequired[str],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesOnlineSaleTextResponseParams = TypedDict('ChristiesOnlineSaleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sale_id': NotRequired[str],
    'sale_number': NotRequired[str],
    'online_sale_id': NotRequired[str],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesOnlineSaleStreamParams = TypedDict('ChristiesOnlineSaleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sale_id': NotRequired[str],
    'sale_number': NotRequired[str],
    'online_sale_id': NotRequired[str],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesPrivateExhibitionDefaultParams = TypedDict('ChristiesPrivateExhibitionDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'exhibition_id': Required[str],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesPrivateExhibitionTextResponseParams = TypedDict('ChristiesPrivateExhibitionTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'exhibition_id': Required[str],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesPrivateExhibitionStreamParams = TypedDict('ChristiesPrivateExhibitionStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'exhibition_id': Required[str],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesPrivateSalesDefaultParams = TypedDict('ChristiesPrivateSalesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'section': NotRequired[Literal['exhibitions', 'categories']],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesPrivateSalesTextResponseParams = TypedDict('ChristiesPrivateSalesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'section': NotRequired[Literal['exhibitions', 'categories']],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesPrivateSalesStreamParams = TypedDict('ChristiesPrivateSalesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'section': NotRequired[Literal['exhibitions', 'categories']],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesResultsDefaultParams = TypedDict('ChristiesResultsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
    'year': NotRequired[int],
    'month': NotRequired[int],
    'type': NotRequired[Literal['live', 'onlineOnly']],
    'location': NotRequired[str],
    'category': NotRequired[str],
    'keyword': NotRequired[str],
}, total=False)

ChristiesResultsTextResponseParams = TypedDict('ChristiesResultsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
    'year': NotRequired[int],
    'month': NotRequired[int],
    'type': NotRequired[Literal['live', 'onlineOnly']],
    'location': NotRequired[str],
    'category': NotRequired[str],
    'keyword': NotRequired[str],
}, total=False)

ChristiesResultsStreamParams = TypedDict('ChristiesResultsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
    'year': NotRequired[int],
    'month': NotRequired[int],
    'type': NotRequired[Literal['live', 'onlineOnly']],
    'location': NotRequired[str],
    'category': NotRequired[str],
    'keyword': NotRequired[str],
}, total=False)

ChristiesSearchDefaultParams = TypedDict('ChristiesSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'keyword': NotRequired[str],
    'availability': NotRequired[Literal['sold', 'available']],
    'sort_by': NotRequired[Literal['relevance', 'date', 'realized_asc', 'realized_desc', 'estimate_asc', 'estimate_desc']],
    'filter_ids': NotRequired[str],
    'estimate_low': NotRequired[str],
    'estimate_high': NotRequired[str],
    'page': NotRequired[int],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesSearchTextResponseParams = TypedDict('ChristiesSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'keyword': NotRequired[str],
    'availability': NotRequired[Literal['sold', 'available']],
    'sort_by': NotRequired[Literal['relevance', 'date', 'realized_asc', 'realized_desc', 'estimate_asc', 'estimate_desc']],
    'filter_ids': NotRequired[str],
    'estimate_low': NotRequired[str],
    'estimate_high': NotRequired[str],
    'page': NotRequired[int],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesSearchStreamParams = TypedDict('ChristiesSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'keyword': NotRequired[str],
    'availability': NotRequired[Literal['sold', 'available']],
    'sort_by': NotRequired[Literal['relevance', 'date', 'realized_asc', 'realized_desc', 'estimate_asc', 'estimate_desc']],
    'filter_ids': NotRequired[str],
    'estimate_low': NotRequired[str],
    'estimate_high': NotRequired[str],
    'page': NotRequired[int],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesSearchAuctionsDefaultParams = TypedDict('ChristiesSearchAuctionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'keyword': NotRequired[str],
    'availability': NotRequired[Literal['past', 'upcoming']],
    'event_type': NotRequired[Literal['Live', 'Online']],
    'category': NotRequired[str],
    'location': NotRequired[str],
    'year': NotRequired[str],
    'sort_by': NotRequired[Literal['end_date_desc', 'end_date_asc']],
    'page': NotRequired[int],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesSearchAuctionsTextResponseParams = TypedDict('ChristiesSearchAuctionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'keyword': NotRequired[str],
    'availability': NotRequired[Literal['past', 'upcoming']],
    'event_type': NotRequired[Literal['Live', 'Online']],
    'category': NotRequired[str],
    'location': NotRequired[str],
    'year': NotRequired[str],
    'sort_by': NotRequired[Literal['end_date_desc', 'end_date_asc']],
    'page': NotRequired[int],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesSearchAuctionsStreamParams = TypedDict('ChristiesSearchAuctionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'keyword': NotRequired[str],
    'availability': NotRequired[Literal['past', 'upcoming']],
    'event_type': NotRequired[Literal['Live', 'Online']],
    'category': NotRequired[str],
    'location': NotRequired[str],
    'year': NotRequired[str],
    'sort_by': NotRequired[Literal['end_date_desc', 'end_date_asc']],
    'page': NotRequired[int],
    'language': NotRequired[Literal['en', 'zh', 'zh-cn', 'fr', 'it', 'es', 'de', 'pt']],
}, total=False)

ChristiesSpecialistDefaultParams = TypedDict('ChristiesSpecialistDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'item_id': Required[str],
}, total=False)

ChristiesSpecialistTextResponseParams = TypedDict('ChristiesSpecialistTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'item_id': Required[str],
}, total=False)

ChristiesSpecialistStreamParams = TypedDict('ChristiesSpecialistStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'item_id': Required[str],
}, total=False)

ChristiesSpecialistsDefaultParams = TypedDict('ChristiesSpecialistsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

ChristiesSpecialistsTextResponseParams = TypedDict('ChristiesSpecialistsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

ChristiesSpecialistsStreamParams = TypedDict('ChristiesSpecialistsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)
