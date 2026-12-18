import pytest

from labkit import load

m = load(__file__, "p05_adapter")


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("0912345678", "84912345678"),
        ("0912 345 678", "84912345678"),
        ("0912.345.678", "84912345678"),
        ("+84912345678", "84912345678"),
        ("84912345678", "84912345678"),
    ],
)
def test_to_international(raw, expected):
    assert m.to_international(raw) == expected


def test_adapter_lets_new_code_use_old_client():
    client = m.LegacySmsClient()
    notifier = m.LegacySmsAdapter(client)

    assert notifier.send("0912 345 678", "Mã OTP: 123456") is True
    assert client.sent == [("84912345678", "Mã OTP: 123456", 1)]


def test_adapter_translates_error_code_to_bool():
    client = m.LegacySmsClient()
    assert m.LegacySmsAdapter(client).send("không-phải-số", "Hi") is False
    assert client.sent == []


def test_code_written_against_notifier_does_not_know_about_legacy_client():
    def notify_all(notifier, phones):
        return [notifier.send(phone, "Khuyến mãi") for phone in phones]

    results = notify_all(m.LegacySmsAdapter(m.LegacySmsClient()), ["0901111111", "0902222222"])
    assert results == [True, True]
