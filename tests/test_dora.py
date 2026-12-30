from dora import (
    load,
    deploys_per_week,
    lead_time_minutes,
    change_failure_rate,
    recovery_minutes,
)


def test_load():
    week = load("data/deploys.csv")

    assert len(week) == 13
    assert week[0].deploy_id == "d01"
    assert week[0].deploy_time <= week[-1].deploy_time


def test_deploys_per_week():
    week = load("data/deploys.csv")

    assert deploys_per_week(week, 7) == 11.0
    assert deploys_per_week(week, 14) == 5.5


def test_lead_time_minutes():
    week = load("data/deploys.csv")

    assert lead_time_minutes(week) == 60.0


def test_change_failure_rate():
    week = load("data/deploys.csv")

    assert change_failure_rate(week) == 18.2


def test_recovery_minutes():
    week = load("data/deploys.csv")

    assert recovery_minutes(week) == [30.0, 90.0]


def test_load_sorted():
    week = load("data/deploys.csv")

    times = [d.deploy_time for d in week]

    assert times == sorted(times)


def test_deploys_per_week_invalid_days():
    import pytest

    week = load("data/deploys.csv")

    with pytest.raises(ValueError):
        deploys_per_week(week, 0)


def test_no_change_deployments():
    week = load("data/deploys.csv")

    rollbacks = [d for d in week if d.kind == "rollback"]

    assert lead_time_minutes(rollbacks) is None
    assert change_failure_rate(rollbacks) is None


def test_recovery_ignores_other_services():
    week = load("data/deploys.csv")

    failed_api = [d for d in week if d.deploy_id == "d07"]

    assert recovery_minutes(failed_api) == []


def test_recovery_median():
    from statistics import median

    week = load("data/deploys.csv")

    assert median(recovery_minutes(week)) == 60.0



