import pytest
from pydantic import ValidationError

from app.config import Settings


def test_max_daily_loss_percent_defaults_to_two_percent():
    configured = Settings(_env_file=None)
    assert configured.max_daily_loss_percent == 2.0


@pytest.mark.parametrize("value", [0, -1, 2.01, 3, 10])
def test_max_daily_loss_percent_rejects_out_of_range(value):
    with pytest.raises(ValidationError):
        Settings(max_daily_loss_percent=value, _env_file=None)


@pytest.mark.parametrize("value", [0.5, 1.0, 2.0])
def test_max_daily_loss_percent_accepts_approved_range(value):
    configured = Settings(max_daily_loss_percent=value, _env_file=None)
    assert configured.max_daily_loss_percent == value
