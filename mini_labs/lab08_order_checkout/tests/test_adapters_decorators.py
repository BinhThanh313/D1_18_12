"""Test Adapter & Decorator Pattern: LegacyVnpayAdapter, RetryPaymentGateway, LoggingPaymentGateway."""

import pytest

from labkit import load_package

domain = load_package(__file__, "orderflow", "domain")
adapters = load_package(__file__, "orderflow", "adapters")

Money = domain.Money
OrderId = domain.OrderId


def test_adapter_maps_vnpay_success_timeout_and_declined():
    client = adapters.LegacyVnpayClient(
        responses=[
            {"code": "00", "txn_id": "VNP-101"},
            {"code": "08", "message": "Gateway timeout"},
            {"code": "51", "message": "Insufficient balance"},
        ]
    )
    gateway = adapters.LegacyVnpayAdapter(client)

    assert gateway.charge(OrderId("ORD-1"), Money(100_000)) == "VNP-101"

    with pytest.raises(domain.PaymentTransientError):
        gateway.charge(OrderId("ORD-2"), Money(100_000))

    with pytest.raises(domain.PaymentDeclinedError):
        gateway.charge(OrderId("ORD-3"), Money(100_000))


def test_retry_decorator_retries_only_transient_errors():
    client = adapters.LegacyVnpayClient(
        responses=[
            {"code": "08", "message": "Timeout 1"},
            {"code": "08", "message": "Timeout 2"},
            {"code": "00", "txn_id": "VNP-OK"},
        ]
    )
    gateway = adapters.RetryPaymentGateway(adapters.LegacyVnpayAdapter(client), max_attempts=3)

    txn_id = gateway.charge(OrderId("ORD-RETRY"), Money(250_000))

    assert txn_id == "VNP-OK"
    assert len(client.calls) == 3


def test_retry_decorator_does_not_retry_declined_error():
    client = adapters.LegacyVnpayClient(
        responses=[
            {"code": "51", "message": "Card declined"},
            {"code": "00", "txn_id": "SHOULD-NOT-BE-CALLED"},
        ]
    )
    gateway = adapters.RetryPaymentGateway(adapters.LegacyVnpayAdapter(client), max_attempts=3)

    with pytest.raises(domain.PaymentDeclinedError):
        gateway.charge(OrderId("ORD-DECLINED"), Money(50_000))

    assert len(client.calls) == 1


def test_stacked_decorators_log_start_and_success_or_error():
    logs: list[str] = []
    client = adapters.LegacyVnpayClient(
        responses=[
            {"code": "08", "message": "Timeout"},
            {"code": "00", "txn_id": "VNP-LOG-1"},
            {"code": "51", "message": "Declined"},
        ]
    )
    gateway = adapters.LoggingPaymentGateway(
        adapters.RetryPaymentGateway(adapters.LegacyVnpayAdapter(client), max_attempts=2),
        sink=logs.append,
    )

    txn = gateway.charge(OrderId("ORD-10"), Money(120_000))
    assert txn == "VNP-LOG-1"

    with pytest.raises(domain.PaymentDeclinedError):
        gateway.charge(OrderId("ORD-11"), Money(90_000))

    assert logs == [
        "START order=ORD-10 amount=120000",
        "SUCCESS order=ORD-10 txn=VNP-LOG-1",
        "START order=ORD-11 amount=90000",
        "ERROR order=ORD-11 type=PaymentDeclinedError",
    ]
