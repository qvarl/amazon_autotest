import pytest
from faker import Faker

fake = Faker()

def get_invalid_emails():
    return [
        pytest.param(f"{fake.user_name()}gmail.com", id="no_at_symbol"),
        pytest.param(f"{fake.user_name()}@", id="no_domain"),
        pytest.param(f"@{fake.domain_name()}", id="no_username"),
        pytest.param(f"{fake.user_name()}@{fake.word()}", id="no_tld"),
    ]