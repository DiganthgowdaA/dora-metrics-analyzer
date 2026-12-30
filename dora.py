import csv
from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Deploy:
    deploy_id: str
    service: str
    commit_time: datetime
    deploy_time: datetime
    kind: str
    result: str


def load(path) -> list[Deploy]:

    deploys = []

    with open(path, newline="") as file:

        reader = csv.DictReader(file)

        for row in reader:

            deploy = Deploy(
                deploy_id=row["deploy_id"],
                service=row["service"],
                commit_time=datetime.fromisoformat(row["commit_time"]),
                deploy_time=datetime.fromisoformat(row["deploy_time"]),
                kind=row["kind"],
                result=row["result"]
            )

            deploys.append(deploy)

    return sorted(deploys, key=lambda x: x.deploy_time)


def deploys_per_week(deploys, days):
    changes = [d for d in deploys if d.kind == "change"]

    if days <= 0:
        raise ValueError("days must be greater than zero")

    return round((len(changes) / days) * 7, 1)


from statistics import median


def lead_time_minutes(deploys):
    changes = [d for d in deploys if d.kind == "change"]

    if not changes:
        return None

    lead_times = [
        (d.deploy_time - d.commit_time).total_seconds() / 60
        for d in changes
    ]

    return float(median(lead_times))



def change_failure_rate(deploys):
    changes = [d for d in deploys if d.kind == "change"]

    if not changes:
        return None

    failed = [d for d in changes if d.result == "failed"]

    return round((len(failed) / len(changes)) * 100, 1)


def recovery_minutes(deploys):
    failures = [
        d for d in deploys
        if d.kind == "change" and d.result == "failed"
    ]

    recovery_times = []

    for failure in failures:
        successful = [
            d for d in deploys
            if d.service == failure.service
            and d.result == "ok"
            and d.deploy_time > failure.deploy_time
        ]

        if successful:
            recovery = min(successful, key=lambda d: d.deploy_time)

            minutes = (
                recovery.deploy_time - failure.deploy_time
            ).total_seconds() / 60

            recovery_times.append(minutes)

    return recovery_times

def report(deploys, days):
    frequency = deploys_per_week(deploys, days)
    lead_time = lead_time_minutes(deploys)
    failure_rate = change_failure_rate(deploys)
    recovery = recovery_minutes(deploys)

    recovery_time = float(median(recovery)) if recovery else None

    print(f"deploys per week: {frequency}")

    if lead_time is None:
        print("lead time (median): n/a")
    else:
        print(f"lead time (median): {lead_time} min")

    if failure_rate is None:
        print("change failure rate: n/a")
    else:
        print(f"change failure rate: {failure_rate}%")

    if recovery_time is None:
        print("recovery time (median): n/a")
    else:
        print(f"recovery time (median): {recovery_time} min")



if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Calculate DORA metrics"
    )

    parser.add_argument("csv_file")
    parser.add_argument("--days", type=int, default=7)

    args = parser.parse_args()

    deploys = load(args.csv_file)

    report(deploys, args.days)




