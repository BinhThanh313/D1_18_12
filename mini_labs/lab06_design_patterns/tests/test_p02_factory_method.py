import pytest

from labkit import load

m = load(__file__, "p02_factory_method")


def test_email_service_given_as_example():
    assert m.EmailNotificationService().notify("an@x.vn", "Hi") == "[email] an@x.vn: Hi"


def test_sms_service():
    assert m.SmsNotificationService().notify("0900", "OTP 1234") == "[sms] 0900: OTP 1234"


def test_new_zalo_channel():
    assert m.ZaloNotificationService().notify("an", "Đơn đã giao") == "[zalo] an: Đơn đã giao"


@pytest.mark.parametrize(
    "service_name",
    ["EmailNotificationService", "SmsNotificationService", "ZaloNotificationService"],
)
def test_every_service_is_used_the_same_way(service_name):
    service = getattr(m, service_name)()
    assert isinstance(service, m.NotificationService)
    assert isinstance(service.create_notifier(), m.Notifier)
