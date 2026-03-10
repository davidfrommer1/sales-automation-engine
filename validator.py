import logging
import re

logger = logging.getLogger(__name__)

EMAIL_REGEX = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")


def validate_deal(deal):
    """Prüft ob der Deal-Betrag positiv ist und eine gültige E-Mail vorhanden ist.

    Gibt True zurück wenn der Deal gültig ist, sonst False.
    """
    deal_id = deal.get("deal_id", "unbekannt")
    errors = []

    betrag = deal.get("betrag")
    if betrag is None or betrag <= 0:
        errors.append(f"Betrag muss positiv sein (ist: {betrag})")

    email = deal.get("email")
    if not email:
        errors.append("E-Mail-Adresse fehlt")
    elif not EMAIL_REGEX.match(email):
        errors.append(f"Ungültige E-Mail-Adresse: {email}")

    if errors:
        for err in errors:
            logger.warning("Deal %s ungültig: %s", deal_id, err)
        return False

    return True
