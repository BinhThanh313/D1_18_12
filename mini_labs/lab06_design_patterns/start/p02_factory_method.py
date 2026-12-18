"""2. Factory Method – class con quyết định tạo đối tượng nào."""

from __future__ import annotations

from abc import ABC, abstractmethod


class Notifier(ABC):
    @abstractmethod
    def send(self, to: str, message: str) -> str: ...


class EmailNotifier(Notifier):
    def send(self, to: str, message: str) -> str:
        return f"[email] {to}: {message}"


class SmsNotifier(Notifier):
    def send(self, to: str, message: str) -> str:
        return f"[sms] {to}: {message}"


class NotificationService(ABC):
    @abstractmethod
    def create_notifier(self) -> Notifier:
        """Factory method."""

    def notify(self, to: str, message: str) -> str:
        return self.create_notifier().send(to, message)


class EmailNotificationService(NotificationService):
    def create_notifier(self) -> Notifier:
        return EmailNotifier()


class SmsNotificationService(NotificationService):
    def create_notifier(self) -> Notifier:
        return SmsNotifier()


class ZaloNotifier(Notifier):
    def send(self, to: str, message: str) -> str:
        return f"[zalo] {to}: {message}"


class ZaloNotificationService(NotificationService):
    def create_notifier(self) -> Notifier:
        return ZaloNotifier()
