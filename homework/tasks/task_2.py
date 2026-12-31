async def magic_func() -> int:
    return 42


async def fix_this_code() -> int:
    # Поставил await, так как возвращался объект coroutine
    return await magic_func()
