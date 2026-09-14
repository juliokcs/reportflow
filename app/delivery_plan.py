import re
from dataclasses import dataclass
from pathlib import Path

from app.report_pairing import ReportPair


EMAIL_PATTERN = re.compile(
    r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
)


@dataclass(frozen=True)
class SellerRecipient:
    seller: str
    email: str
    subject: str


@dataclass(frozen=True)
class EmailDelivery:
    seller: str
    recipient: str
    subject: str
    attachments: tuple[Path, ...]


@dataclass(frozen=True)
class DeliveryPlan:
    deliveries: tuple[EmailDelivery, ...]
    errors: tuple[str, ...]

    @property
    def is_ready(self):
        return (
            bool(self.deliveries)
            and not self.errors
        )


def normalize_seller_name(seller):
    return " ".join(seller.split()).casefold()


def build_delivery_plan(report_pairs, recipients):
    recipient_by_seller = {}
    invalid_recipient_keys = set()
    errors = []

    for recipient in recipients:
        seller_key = normalize_seller_name(
            recipient.seller
        )

        if not seller_key:
            errors.append(
                "Existe um destinatário sem nome de vendedor."
            )
            continue

        if seller_key in recipient_by_seller:
            errors.append(
                f"Destinatário duplicado: {recipient.seller}"
            )
            continue

        recipient_by_seller[seller_key] = recipient

        if not EMAIL_PATTERN.fullmatch(
            recipient.email.strip()
        ):
            errors.append(
                f"E-mail inválido: {recipient.seller}"
            )
            invalid_recipient_keys.add(seller_key)

        if not recipient.subject.strip():
            errors.append(
                f"Assunto vazio: {recipient.seller}"
            )
            invalid_recipient_keys.add(seller_key)

    deliveries = []
    report_keys = set()

    for pair in report_pairs:
        seller_key = normalize_seller_name(pair.seller)

        if seller_key in report_keys:
            errors.append(
                f"Relatórios duplicados: {pair.seller}"
            )
            continue

        report_keys.add(seller_key)

        recipient = recipient_by_seller.get(seller_key)

        if recipient is None:
            errors.append(
                f"Sem destinatário: {pair.seller}"
            )
            continue

        if seller_key in invalid_recipient_keys:
            continue

        deliveries.append(
            EmailDelivery(
                seller=pair.seller,
                recipient=recipient.email.strip(),
                subject=recipient.subject.strip(),
                attachments=(
                    pair.sales_pdf,
                    pair.clients_pdf
                )
            )
        )

    for seller_key, recipient in (
        recipient_by_seller.items()
    ):
        if seller_key not in report_keys:
            errors.append(
                f"Sem relatórios: {recipient.seller}"
            )

    deliveries.sort(
        key=lambda delivery: (
            delivery.seller.casefold()
        )
    )

    return DeliveryPlan(
        deliveries=tuple(deliveries),
        errors=tuple(errors)
    )