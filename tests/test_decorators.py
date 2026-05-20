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


@pytest.mark.parametrize("invalid_timeout", [True, False, "10", [], {}, None])
def test_task_decorator_invalid_type_timeout(invalid_timeout):
    with pytest.raises(TypeError, match=POSITIVE_FINITE_MESSAGE):
        @task(timeout=invalid_timeout)
        async def sample_task():
            pass


@pytest.mark.parametrize(
    "invalid_timeout",
    [0, -1, -5.5, float("inf"), float("-inf"), float("nan")],
)
def test_task_decorator_invalid_value_timeout(invalid_timeout):
    with pytest.raises(ValueError, match=POSITIVE_FINITE_MESSAGE):
        @task(timeout=invalid_timeout)
        async def sample_task():
            pass
