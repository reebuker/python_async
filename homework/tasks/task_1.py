from asyncio import Task
import asyncio
from typing import Callable, Coroutine, Any


async def await_my_func(f: Callable[..., Coroutine] | Task | Coroutine) -> Any:
    # На вход приходит одна из стадий жизненного цикла корутины, 
    # необходимо вернуть результат её выполнения.

    if isinstance(f, Callable):
        result_coroutine = f()
        return await result_coroutine
    elif isinstance(f, Task):
        return await f
    elif isinstance(f, Coroutine):
        return await f
    else:
        raise ValueError('invalid argument')
    

