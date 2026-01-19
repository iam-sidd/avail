from avail.load_model.dimensions import LoadDimension, LoadState
from avail.domain.risk.enums import RiskBand
from avail.risk.risk_evaluator import evaluate_risk


def test_high_load_triggers_high_risk():
    load_states = {
        LoadDimension.ACUTE: LoadState.HIGH,
        LoadDimension.CUMULATIVE: LoadState.MEDIUM,
        LoadDimension.VOLATILITY: LoadState.LOW,
    }

    risk = evaluate_risk(load_states=load_states)

    assert risk == RiskBand.HIGH

def test_multiple_medium_loads_trigger_medium_risk():
    load_states = {
        LoadDimension.ACUTE: LoadState.MEDIUM,
        LoadDimension.CUMULATIVE: LoadState.MEDIUM,
        LoadDimension.VOLATILITY: LoadState.LOW,
    }

    risk = evaluate_risk(load_states=load_states)

    assert risk == RiskBand.MEDIUM

def test_all_low_loads_trigger_low_risk():
    load_states = {
        LoadDimension.ACUTE: LoadState.LOW,
        LoadDimension.CUMULATIVE: LoadState.LOW,
        LoadDimension.VOLATILITY: LoadState.LOW,
    }

    risk = evaluate_risk(load_states=load_states)

    assert risk == RiskBand.LOW

def test_single_medium_load_does_not_trigger_medium_risk():
    load_states = {
        LoadDimension.ACUTE: LoadState.MEDIUM,
        LoadDimension.CUMULATIVE: LoadState.LOW,
        LoadDimension.VOLATILITY: LoadState.LOW,
    }

    risk = evaluate_risk(load_states=load_states)

    assert risk == RiskBand.LOW

