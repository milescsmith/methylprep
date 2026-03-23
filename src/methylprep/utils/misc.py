from collections.abc import Callable
from functools import wraps
from typing import Any
from warnings import warn


def depreciated(func: Callable[..., Any]) -> Callable[..., Any]:
    @wraps(func)
    def __inner(*args: Any, **kwargs: Any) -> Callable[..., Any]:
        warn(f"{func.__name__} is depreciated", stacklevel=2)
        return func(*args, **kwargs)

    return __inner
