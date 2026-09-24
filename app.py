"""Small sandbox module with real, safe TODOs for Claude to work on."""


def call_webhook(url, payload):
    """Sends `payload` to `url`.

    TODO: add retry logic — retry up to 3 times on failure, with a short
    delay between attempts, before giving up and raising.
    """
    raise NotImplementedError


def is_valid_ticket_id(ticket_id):
    """Returns True if `ticket_id` looks like a valid ticket id.

    TODO: implement validation — a valid id looks like "TICKET-" followed
    by one or more uppercase letters/digits, e.g. "TICKET-R1", "TICKET-42".
    """
    raise NotImplementedError
