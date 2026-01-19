def test_rest_reduces_future_risk():
    from avail.decision_logic.simulation import simulate_scenario
    from avail.load_model.dimensions import LoadDimension, LoadState

    current = {
        LoadDimension.ACUTE: LoadState.HIGH,
        LoadDimension.CUMULATIVE: LoadState.HIGH,
        LoadDimension.RECOVERY_DEBT: LoadState.HIGH,
        LoadDimension.VOLATILITY: LoadState.HIGH,
    }

    projected = simulate_scenario(
        scenario="Rest",
        current_load_states=current,
    )

    assert projected[LoadDimension.ACUTE] == LoadState.LOW
    assert projected[LoadDimension.RECOVERY_DEBT] == LoadState.LOW

