"""Offline intent validation; does not send email."""
from urllib.parse import urlsplit


def validate_intent(intent, approved_destinations):
    required = ('venture_id', 'client_id', 'event_id', 'template_version', 'sender_id', 'idempotency_key', 'cta_url')
    errors = [key for key in required if not isinstance(intent.get(key), str) or not intent[key].strip()]
    for key in ('consent_verified', 'sender_approved', 'template_approved'):
        if intent.get(key) is not True:
            errors.append(key)
    if intent.get('suppressed') is not False:
        errors.append('suppressed')
    url = intent.get('cta_url')
    try:
        parsed = urlsplit(url if isinstance(url, str) else '')
        if parsed.scheme != 'https' or not parsed.hostname or parsed.username or parsed.password or url not in approved_destinations.get(intent.get('venture_id'), ()):
            errors.append('cta_not_approved')
    except ValueError:
        errors.append('cta_not_approved')
    return {'valid': not errors, 'errors': errors, 'live_send': False}
