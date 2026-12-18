from labkit import load

m = load(__file__, "p03_abstract_factory")


def test_vnpay_example():
    factory = m.VnpayFactory()
    transaction_id = m.checkout(factory, 100_000)
    assert transaction_id == "VNPAY-1"
    assert m.refund(factory, transaction_id) is True


def test_momo_family():
    factory = m.MomoFactory()
    assert isinstance(factory, m.PaymentProviderFactory)
    gateway = factory.create_gateway()
    assert gateway.charge(50_000) == "MOMO-1"
    assert gateway.charge(70_000) == "MOMO-2"


def test_products_of_one_family_work_together():
    momo = m.MomoFactory()
    transaction_id = m.checkout(momo, 100_000)
    assert m.refund(momo, transaction_id) is True


def test_families_do_not_mix():
    vnpay_transaction = m.checkout(m.VnpayFactory(), 100_000)
    assert m.refund(m.MomoFactory(), vnpay_transaction) is False
