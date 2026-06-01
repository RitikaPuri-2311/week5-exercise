"""
decorators.py

Concepts Covered:
- Decorators
- Decorator Arguments
- lru_cache
"""

import time
import functools


def timer(func):

    def wrapper(
        *args,
        **kwargs
    ):

        start = time.time()

        result = func(
            *args,
            **kwargs
        )

        end = time.time()

        print(
            f"Execution Time: "
            f"{end-start:.4f}s"
        )

        return result

    return wrapper


def retry(times=3):

    def decorator(func):

        def wrapper(
            *args,
            **kwargs
        ):

            for attempt in range(
                times
            ):

                try:

                    return func(
                        *args,
                        **kwargs
                    )

                except Exception:

                    print(
                        f"Retry "
                        f"{attempt+1}"
                    )

            return None

        return wrapper

    return decorator


@functools.lru_cache(
    maxsize=None
)
def expensive_recommendation():

    print(
        "Computing recommendation..."
    )

    return (
        "Interstellar"
    )