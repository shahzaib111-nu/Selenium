import pytest


# Retry up to 3 times (2 seconds apart) if it fails, e.g. because of a slow network
@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.flaky(reruns=3, reruns_delay=2)
def test_inventory_displayed(inventory_page):
    assert inventory_page.is_inventory_displayed(), "Product list is not visible"
