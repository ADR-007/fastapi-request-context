"""Tests for is_async function."""

from collections.abc import Coroutine
from inspect import markcoroutinefunction
from typing import Any

from fastapi_request_context.validation import is_async


def test_async_function() -> None:
    """Test that async functions are detected."""

    async def async_func() -> None:
        pass

    assert is_async(async_func) is True


def test_marked_coroutine_function() -> None:
    async def async_func() -> None:
        pass

    @markcoroutinefunction
    def marked_func() -> Coroutine[Any, Any, None]:
        return async_func()

    assert is_async(marked_func) is True


def test_sync_function() -> None:
    """Test that sync functions are detected."""

    def sync_func() -> None:
        pass

    assert is_async(sync_func) is False


def test_async_callable_class() -> None:
    """Test that classes with async __call__ are detected."""

    class AsyncCallable:
        async def __call__(self) -> None:
            pass

    assert is_async(AsyncCallable()) is True


def test_sync_callable_class() -> None:
    """Test that classes with sync __call__ are detected."""

    class SyncCallable:
        def __call__(self) -> None:
            pass

    assert is_async(SyncCallable()) is False


def test_lambda() -> None:
    """Test that lambdas are detected as sync."""
    assert is_async(lambda: None) is False
