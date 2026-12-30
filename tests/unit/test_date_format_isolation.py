##############################################################################
# Copyright (C) 2018, 2019, 2020 Dominic O'Kane
##############################################################################

from financepy.utils.date_format import (
    DateFormatTypes,
    get_date_format,
    set_date_format,
)

########################################################################################


def test_a_test_can_change_the_global_date_format():
    set_date_format(DateFormatTypes.UK_LONGEST)
    assert get_date_format() is DateFormatTypes.UK_LONGEST


def test_the_next_test_starts_from_the_default_date_format():
    # The previous test left UK_LONGEST behind; the fixture in conftest.py has
    # to have put the default back.
    assert get_date_format() is DateFormatTypes.UK_LONG
