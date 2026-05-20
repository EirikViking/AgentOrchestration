import pytest
from src.sdk.decorators import task, agent, on_event


def test_task_decorator_valid_timeout():
    # Valid timeout values should not raise any exceptions
    @task(timeout=10)
    async def sample_task_1():
        pass
    assert sample_task_1.__task_config__["timeout"] == 10

    @task(timeout=5.5)
    async def sample_task_2():
        pass
    assert sample_task_2.__task_config__["timeout"] == 5.5


def test_task_decorator_invalid_type_timeout():
    # Invalid timeout types (bool, str, list, dict, None) should raise TypeError
    with pytest.raises(TypeError, match="timeout must be a number"):
        @task(timeout=True)
        async def t1():
            pass

    with pytest.raises(TypeError, match="timeout must be a number"):
        @task(timeout="10")
        async def t2():
            pass

    with pytest.raises(TypeError, match="timeout must be a number"):
        @task(timeout=None)
        async def t3():
            pass


def test_task_decorator_invalid_value_timeout():
    # Zero or negative timeout values should raise ValueError
    with pytest.raises(ValueError, match="timeout must be strictly positive"):
        @task(timeout=0)
        async def t1():
            pass

    with pytest.raises(ValueError, match="timeout must be strictly positive"):
        @task(timeout=-5)
        async def t2():
            pass
