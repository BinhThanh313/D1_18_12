import pytest

from labkit import load

srp = load(__file__, "srp")
ocp = load(__file__, "ocp")
lsp = load(__file__, "lsp")
isp = load(__file__, "isp")
dip = load(__file__, "dip")


# ---------- S ----------

INVOICE = srp.Invoice(
    number="HD-001",
    customer_email="an@example.com",
    lines=[srp.Line("Áo thun", 150_000, 2), srp.Line("Mũ", 90_000, 1)],
)


def make_workflow(renderer=None):
    sender = srp.InvoiceSender()
    workflow = srp.InvoiceWorkflow(
        srp.InvoiceCalculator(), renderer or srp.InvoiceRenderer(), sender
    )
    return workflow, sender


def test_srp_calculator():
    assert srp.InvoiceCalculator().total(INVOICE) == 390_000


def test_srp_workflow_behaves_like_old_service():
    old = srp.InvoiceService()
    workflow, sender = make_workflow()
    assert workflow.process(INVOICE) == old.process(INVOICE)
    assert sender.outbox == old.outbox


def test_srp_renderer_can_be_swapped():
    class HtmlRenderer(srp.InvoiceRenderer):
        def render(self, invoice, total):
            return f"<h1>{invoice.number}</h1><p>{total}</p>"

    workflow, sender = make_workflow(HtmlRenderer())
    assert workflow.process(INVOICE) == "<h1>HD-001</h1><p>390000</p>"
    assert sender.outbox == [("an@example.com", "<h1>HD-001</h1><p>390000</p>")]


# ---------- O ----------


def test_ocp_fixed_discount_never_exceeds_amount():
    assert ocp.FixedDiscount(50_000).apply(300_000) == 50_000
    assert ocp.FixedDiscount(50_000).apply(30_000) == 30_000


@pytest.mark.parametrize(("amount", "discount"), [(1_000_000, 150_000), (2_000_000, 200_000)])
def test_ocp_vip_discount_is_capped(amount, discount):
    assert ocp.VipDiscount().apply(amount) == pytest.approx(discount)


def test_ocp_rules_combine_without_changing_checkout_total():
    rules = [ocp.PercentDiscount(0.1), ocp.FixedDiscount(50_000), ocp.VipDiscount()]
    # 1.000.000 - 100.000 - 50.000 - 150.000
    assert ocp.checkout_total(1_000_000, rules) == pytest.approx(700_000)


def test_ocp_total_never_negative():
    assert ocp.checkout_total(40_000, [ocp.FixedDiscount(50_000), ocp.VipDiscount()]) == 0


# ---------- L ----------


def test_lsp_old_design_breaks_substitution():
    payments = [lsp.OldPayment(), lsp.OldGiftCardPayment()]
    with pytest.raises(NotImplementedError):
        [payment.refund("TX-1") for payment in payments]


def refundable_classes():
    return lsp.RefundablePaymentMethod.__subclasses__()


def test_lsp_gift_card_is_a_payment_but_not_refundable():
    gift = lsp.GiftCardPayment()
    assert isinstance(gift, lsp.PaymentMethod)
    assert not isinstance(gift, lsp.RefundablePaymentMethod)
    assert gift.pay(100_000) == "gift card paid 100000"


def test_lsp_every_refundable_method_really_refunds():
    classes = refundable_classes()
    assert {cls.__name__ for cls in classes} >= {"CardPayment", "WalletPayment"}
    for cls in classes:
        assert "refunded TX-9" in cls().refund("TX-9")


def test_lsp_refund_all():
    methods = [lsp.CardPayment(), lsp.WalletPayment()]
    assert lsp.refund_all(methods, "TX-1") == ["card refunded TX-1", "wallet refunded TX-1"]


# ---------- I ----------


def test_isp_old_printer_is_forced_to_fake_methods():
    with pytest.raises(NotImplementedError):
        isp.OldSimplePrinter().scan_document("cv.pdf")


def test_isp_simple_printer_only_prints():
    printer = isp.SimplePrinter()
    assert isinstance(printer, isp.Printer)
    assert not isinstance(printer, isp.Scanner)
    assert not hasattr(printer, "fax_document")


def test_isp_office_machine_prints_and_scans():
    machine = isp.OfficeMachine()
    assert isinstance(machine, isp.Printer)
    assert isinstance(machine, isp.Scanner)
    assert machine.scan_document("cv.pdf") == "scanned cv.pdf"


def test_isp_print_all():
    printers = [isp.SimplePrinter(), isp.OfficeMachine()]
    assert isp.print_all(printers, "cv.pdf") == ["printed cv.pdf", "printed cv.pdf"]


# ---------- D ----------


def test_dip_old_service_cannot_even_be_created_in_a_test():
    with pytest.raises(ConnectionError):
        dip.OldOrderService()


@pytest.fixture
def order_service():
    repo = dip.InMemoryOrderRepository([dip.Order(1, 500_000), dip.Order(2, 90_000, "cancelled")])
    return dip.OrderService(repo), repo


def test_dip_mark_paid_updates_and_saves(order_service):
    service, repo = order_service
    assert service.mark_paid(1).status == "paid"
    assert repo.get(1).status == "paid"


def test_dip_unknown_order(order_service):
    service, _ = order_service
    with pytest.raises(dip.OrderNotFoundError):
        service.mark_paid(99)


def test_dip_cancelled_order_cannot_be_paid(order_service):
    service, _ = order_service
    with pytest.raises(dip.InvalidOrderStateError):
        service.mark_paid(2)


def test_dip_order_cannot_be_paid_twice(order_service):
    service, _ = order_service
    service.mark_paid(1)
    with pytest.raises(dip.InvalidOrderStateError):
        service.mark_paid(1)
