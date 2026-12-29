# Copyright (C) 2018, 2019, 2020 Dominic O'Kane

import numpy as np
import pytest
from scipy.integrate import quad

from financepy.models.cds_fast_model import cds_fast_value
from financepy.products.credit.cds import CDS
from financepy.utils.date import Date

CPN = 0.01
SPREAD = 0.012
RECOVERY = 0.40
NOTIONAL = 1_000_000.0
T_EFF = 0.0
T_MAT = 5.0

RATES = [0.02, 0.0001, 0.00005, 0.0, -0.00005, -0.0001, -0.0002, -0.005]

########################################################################################


def exact_ir_dv01(rate):
    """With flat hazard rate h and interest rate r the value depends on r through
    the annuity, the integral of exp(-(r + h) t), whose derivative is known."""

    kappa = 365.0 / 360.0
    hazard_rate = kappa * SPREAD / (1.0 - RECOVERY)

    integral = quad(lambda t: t * np.exp(-(rate + hazard_rate) * t), T_EFF, T_MAT)[0]

    return -0.0001 * NOTIONAL * kappa * (SPREAD - CPN) * integral


########################################################################################


@pytest.mark.parametrize("rate", RATES)
def test_ir_dv01_near_and_below_zero_rates(rate):
    ir_dv01 = cds_fast_value(
        CPN, SPREAD, T_EFF, T_MAT, 0.0, rate, RECOVERY, RECOVERY, NOTIONAL
    )[5]

    assert ir_dv01 == pytest.approx(exact_ir_dv01(rate), rel=1e-6)


def test_fast_approximation_of_a_cds_at_minus_one_basis_point():
    """An array of rates gives the same results as the rates one by one."""

    value_dt = Date(15, 6, 2024)
    cds = CDS(value_dt, Date(20, 6, 2029), CPN, NOTIONAL)

    by_rate = [cds.value_fast_approx(value_dt, rate, SPREAD) for rate in RATES]
    together = cds.value_fast_approx(value_dt, np.array(RATES), SPREAD)

    assert np.all(np.isfinite(by_rate))
    assert np.transpose(by_rate) == pytest.approx(np.array(together), rel=1e-12)
