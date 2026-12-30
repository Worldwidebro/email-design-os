import unittest
from email_os.policy import validate_intent

class PolicyTests(unittest.TestCase):
    def test_missing_fails_closed(self):
        self.assertFalse(validate_intent({}, {})['valid'])

    def test_valid_offline_only(self):
        intent = dict(venture_id='v', client_id='c', event_id='e', template_version='t1', sender_id='s', idempotency_key='k', cta_url='https://example.com/book', consent_verified=True, sender_approved=True, template_approved=True, suppressed=False)
        approved = {'v': [intent['cta_url']]}
        result = validate_intent(intent, approved)
        self.assertTrue(result['valid'])
        self.assertFalse(result['live_send'])
        self.assertFalse(validate_intent(dict(intent, suppressed=True), approved)['valid'])
        self.assertFalse(validate_intent(dict(intent, venture_id='other'), approved)['valid'])
        self.assertFalse(validate_intent(dict(intent, consent_verified=False), approved)['valid'])

if __name__ == '__main__':
    unittest.main()
