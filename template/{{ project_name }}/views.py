from collections.abc import AsyncIterator, Iterable, Iterator

from asgiref.sync import sync_to_async
from django.contrib.staticfiles.views import serve
from django.http import HttpRequest, HttpResponseBase, StreamingHttpResponse
from django.utils.cache import patch_cache_control


async def serve_static(request: HttpRequest, path: str) -> HttpResponseBase:
    """staticfiles' serve() for DEBUG, with a body Django's ASGI handler streams without a warning.

    serve() answers with a FileResponse over a synchronous file iterator, and the handler warns
    about every such response. file_serving.py serves STATIC_ROOT outside DEBUG.
    """
    response = await sync_to_async(serve)(request, path)
    # serve() sends Last-Modified without Cache-Control, so a browser may reuse a file
    # heuristically, such as tailwind.css after a rebuild. A 304 keeps revalidation cheap.
    # mise run runserver passes --nostatic, so Daphne's runserver leaves /static/ to this view.
    patch_cache_control(response, no_cache=True)
    if isinstance(response, StreamingHttpResponse):
        content = response.streaming_content
        if isinstance(content, Iterable):
            response.streaming_content = _read(iter(content))
    return response


async def _read(chunks: Iterator[bytes]) -> AsyncIterator[bytes]:
    # Each read runs in a thread; the file object stays on the response, which closes it.
    while (chunk := await sync_to_async(_next)(chunks)) is not None:
        yield chunk


def _next(chunks: Iterator[bytes]) -> bytes | None:
    return next(chunks, None)
