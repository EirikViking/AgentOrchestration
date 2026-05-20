import asyncio

import pytest
from src.sdk.decorators import task


POSITIVE_FINITE_MESSAGE = "timeout must be a positive finite number"


def test_task_decorator_valid_timeout():
    @task(timeout=10)
    async def sample_task_1():
        pass

    assert sample_task_1.__task_config__["timeout"] == 10

    @task(timeout=5.5)
    async def sample_task_2():
        pass

    assert sample_task_2.__task_config__["timeout"] == 5.5


def test_task_decorator_default_timeout_still_executes():
    @task()
    async def sample_task():
        return "ok"

    assert sample_task.__task_config__["timeout"] == 300
    assert asyncio.run(sample_task()) == "ok"


@pytest.mark.parametrize("invalid_timeout", [True, False, "10", [], {}, None])
def test_task_decorator_rejects_invalid_types_at_creation(invalid_timeout):
    with pytest.raises(TypeError, match=POSITIVE_FINITE_MESSAGE):
        task(timeout=invalid_timeout)


@pytest.mark.parametrize(
    "invalid_timeout",
    [0, -1, -5.5, float("inf"), float("-inf"), float("nan"), 10**1000],
)
def test_task_decorator_rejects_invalid_values_at_creation(invalid_timeout):
    with pytest.raises(ValueError, match=POSITIVE_FINITE_MESSAGE):
        task(timeout=invalid_timeout)
