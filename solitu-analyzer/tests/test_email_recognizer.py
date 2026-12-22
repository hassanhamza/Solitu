import pytest

from tests import assert_result
from solitu_analyzer.predefined_recognizers import EmailRecognizer


@pytest.fixture(scope="module")
def recognizer():
    return EmailRecognizer()


@pytest.fixture(scope="module")
def entities():
    return ["EMAIL_ADDRESS"]


@pytest.mark.parametrize(
    "text, expected_len, expected_positions",
    [
        # fmt: off
        # valid email addresses
        ("info@solitu.site", 1, ((0, 16),),),
        ("my email address is info@solitu.site", 1, ((20, 36),),),
        ("try one of these emails: info@solitu.site or anotherinfo@solitu.site",
            2,
         ((25, 41), (45, 68),),),
        # valid internationalized (IDN / RFC 3490 punycode) email addresses
        ("user@xn--80ak6aa92e.com", 1, ((0, 23),),),
        ("a@xn--d1acufc.xn--p1ai", 1, ((0, 22),),),
        ("my email is user@xn--80ak6aa92e.com today", 1, ((12, 35),),),
        # invalid email address
        ("my email is info@solitu.", 0, ()),
        # non-email text is still not matched
        ("this is not an email: hello-world here", 0, ()),
        # fmt: on
    ],
)
def test_when_all_email_addresses_then_succeed(
    text, expected_len, expected_positions, recognizer, entities, max_score
):
    results = recognizer.analyze(text, entities)
    assert len(results) == expected_len
    for res, (st_pos, fn_pos) in zip(results, expected_positions):
        assert_result(res, entities[0], st_pos, fn_pos, max_score)
