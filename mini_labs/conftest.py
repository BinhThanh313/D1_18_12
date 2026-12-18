import labkit


def pytest_addoption(parser):
    parser.addoption(
        "--target",
        choices=["start", "solution"],
        default="solution",
        help="Chạy test với code trong solution/ (mặc định – bài làm hoàn chỉnh) hoặc start/ (đề gốc)",
    )


def pytest_configure(config):
    labkit.TARGET = config.getoption("--target")


def pytest_report_header(config):
    return f"mini_labs: đang test thư mục {labkit.TARGET}/"
