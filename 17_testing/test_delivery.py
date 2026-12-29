"""Practice pytest against a local transport. The exercise has separate checks."""

from unittest.mock import Mock

import pytest


@pytest.fixture
def transport():
    return Mock(return_value="queued")


@pytest.mark.parametrize("subject", ["billing", "delivery"])
def test_transport(transport, subject):
    assert transport(subject) == "queued"
    transport.assert_called_once_with(subject)
