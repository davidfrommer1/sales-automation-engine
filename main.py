import logging

from audit import log_action, new_run
from config import setup_logging
from crm_client import get_won_deals
from invoice_client import create_invoice
from project_board import create_project_board
from validator import validate_deal

logger = logging.getLogger(__name__)


def main():
    setup_logging()
    run_id = new_run()
    logger.info("=== Sales-Automatisierung gestartet (run_id=%s) ===", run_id)
    log_action("automation_start", "SUCCESS")

    deals = get_won_deals()
    if not deals:
        logger.info("Keine gewonnenen Deals gefunden — nichts zu tun.")
        log_action("crm_query", "SUCCESS", detail="Keine Deals gefunden", extra={"deal_count": 0})
        return

    invoices_created = 0
    boards_created = 0

    for deal in deals:
        deal_id = deal["deal_id"]
        logger.info("--- Verarbeite Deal %s (%s) ---", deal_id, deal["kunde"])

        if not validate_deal(deal):
            logger.warning("Deal %s übersprungen (Validierung fehlgeschlagen)", deal_id)
            log_action("deal_validate", "FAIL", deal_id=deal_id, detail="Validierung fehlgeschlagen")
            continue

        log_action("deal_validate", "SUCCESS", deal_id=deal_id)

        try:
            invoice_id = create_invoice(deal)
            if invoice_id:
                invoices_created += 1
        except Exception:
            logger.error("Unerwarteter Fehler bei Rechnungserstellung für Deal %s", deal_id, exc_info=True)
            log_action("invoice_create", "FAIL", deal_id=deal_id, detail="Unerwarteter Fehler")

        try:
            board_path = create_project_board(deal)
            if board_path:
                boards_created += 1
        except Exception:
            logger.error("Unerwarteter Fehler bei Board-Erstellung für Deal %s", deal_id, exc_info=True)
            log_action("board_create", "FAIL", deal_id=deal_id, detail="Unerwarteter Fehler")

    log_action(
        "automation_end",
        "SUCCESS",
        extra={
            "deals_total": len(deals),
            "invoices_created": invoices_created,
            "boards_created": boards_created,
        },
    )
    logger.info("=== Zusammenfassung ===")
    logger.info("Deals verarbeitet: %d", len(deals))
    logger.info("Rechnungen erstellt: %d", invoices_created)
    logger.info("Projekt-Boards erstellt: %d", boards_created)
    logger.info("=== Sales-Automatisierung beendet ===")


if __name__ == "__main__":
    main()
