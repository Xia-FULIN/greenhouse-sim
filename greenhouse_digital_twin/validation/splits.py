"""Deterministic AGC train/validation split definitions."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Iterable, Mapping, Sequence

from ..data.schema import Observation


@dataclass(frozen=True)
class AGCSplit:
    calibration: tuple[Observation, ...]
    temporal_validation: tuple[Observation, ...]
    compartment_validation: tuple[Observation, ...]
    reference: tuple[Observation, ...]
    cutoff_by_team: Mapping[str, datetime]


DEFAULT_CALIBRATION_TEAMS = ("tomatonuts", "mugrow", "agrifusion")
DEFAULT_COMPARTMENT_VALIDATION_TEAMS = ("ideas", "trigger")
DEFAULT_REFERENCE_TEAMS = ("reference",)


def _validate_team_roles(
    calibration_teams: Sequence[str],
    compartment_validation_teams: Sequence[str],
    reference_teams: Sequence[str],
    *,
    temporal_validation_teams: Sequence[str] | None = None,
) -> None:
    """Reject duplicate or overlapping data roles before constructing splits.

    Temporal validation may reuse calibration compartments because its rows
    are separated by a strict calendar boundary. Compartment validation and
    the reference audit set, however, must remain distinct from calibration
    and from one another. A temporal role may not reuse either held-out role.
    """
    roles = {
        "calibration": tuple(calibration_teams),
        "compartment_validation": tuple(compartment_validation_teams),
        "reference": tuple(reference_teams),
    }
    if temporal_validation_teams is not None:
        roles["temporal_validation"] = tuple(temporal_validation_teams)
    for name, teams in roles.items():
        if any(not isinstance(team, str) or not team.strip() for team in teams):
            raise ValueError(f"{name} team names must be non-empty strings")
        if len(set(teams)) != len(teams):
            raise ValueError(f"{name} team names must be unique")

    calibration = set(roles["calibration"])
    compartment = set(roles["compartment_validation"])
    reference = set(roles["reference"])
    overlaps = {
        "calibration/compartment_validation": sorted(calibration & compartment),
        "calibration/reference": sorted(calibration & reference),
        "compartment_validation/reference": sorted(compartment & reference),
    }
    if temporal_validation_teams is not None:
        temporal = set(roles["temporal_validation"])
        overlaps["temporal_validation/compartment_validation"] = sorted(temporal & compartment)
        overlaps["temporal_validation/reference"] = sorted(temporal & reference)
    conflicts = {name: teams for name, teams in overlaps.items() if teams}
    if conflicts:
        raise ValueError(f"AGC split team roles must be disjoint: {conflicts}")


def split_agc_observations(
    observations: Iterable[Observation],
    calibration_teams: Sequence[str] = DEFAULT_CALIBRATION_TEAMS,
    compartment_validation_teams: Sequence[str] = DEFAULT_COMPARTMENT_VALIDATION_TEAMS,
    reference_teams: Sequence[str] = DEFAULT_REFERENCE_TEAMS,
    calibration_fraction: float = 0.70,
) -> AGCSplit:
    """Build a documented cross-compartment and time split.

    Calibration teams use their early 70% time window for calibration and late
    30% for temporal validation.  Held-out teams are never used for parameter
    calibration. The reference compartment remains a separate audit set.
    """

    if not 0.0 < calibration_fraction < 1.0:
        raise ValueError("calibration_fraction must be between 0 and 1")
    _validate_team_roles(calibration_teams, compartment_validation_teams, reference_teams)
    grouped: dict[str, list[Observation]] = {}
    for observation in observations:
        grouped.setdefault(observation.team, []).append(observation)
    for rows in grouped.values():
        rows.sort(key=lambda row: row.timestamp)

    calibration: list[Observation] = []
    temporal: list[Observation] = []
    cutoffs: dict[str, datetime] = {}
    for team in calibration_teams:
        rows = grouped.get(team, [])
        if not rows:
            raise ValueError(f"no observations found for calibration team: {team}")
        split_index = max(1, min(len(rows) - 1, int(len(rows) * calibration_fraction)))
        cutoff = rows[split_index].timestamp
        # Keep duplicate samples at one physical timestamp on the same side
        # of the split; slicing solely by row index can leak one timestamp
        # across calibration and temporal validation.
        calibration_rows = [row for row in rows if row.timestamp < cutoff]
        temporal_rows = [row for row in rows if row.timestamp >= cutoff]
        if not calibration_rows or not temporal_rows:
            raise ValueError(f"timestamp boundary produced an empty split for calibration team: {team}")
        calibration.extend(calibration_rows)
        temporal.extend(temporal_rows)
        cutoffs[team] = cutoff

    compartment: list[Observation] = []
    for team in compartment_validation_teams:
        if team not in grouped:
            raise ValueError(f"no observations found for held-out team: {team}")
        compartment.extend(grouped[team])

    reference: list[Observation] = []
    for team in reference_teams:
        if team not in grouped:
            raise ValueError(f"no observations found for reference team: {team}")
        reference.extend(grouped[team])

    return AGCSplit(
        calibration=tuple(calibration),
        temporal_validation=tuple(temporal),
        compartment_validation=tuple(compartment),
        reference=tuple(reference),
        cutoff_by_team=cutoffs,
    )


def split_agc_observations_by_calendar_cutoff(
    observations: Iterable[Observation],
    cutoff: datetime,
    calibration_teams: Sequence[str] = DEFAULT_CALIBRATION_TEAMS,
    compartment_validation_teams: Sequence[str] = DEFAULT_COMPARTMENT_VALIDATION_TEAMS,
    reference_teams: Sequence[str] = DEFAULT_REFERENCE_TEAMS,
    temporal_validation_teams: Sequence[str] | None = None,
    temporal_end_exclusive: datetime | None = None,
) -> AGCSplit:
    """Split observations at one fixed timestamp shared across teams.

    Unlike :func:`split_agc_observations`, this does not derive a separate
    boundary from each team's row count. The timestamp must be timezone-aware;
    calibration rows are strictly before it and temporal-validation rows are
    at or after it. This is a partitioning utility, not a claim that the
    resulting windows are independent of shared weather or operations.
    """

    if cutoff.tzinfo is None or cutoff.utcoffset() is None:
        raise ValueError("calendar cutoff must be timezone-aware")
    if temporal_end_exclusive is not None:
        if temporal_end_exclusive.tzinfo is None or temporal_end_exclusive.utcoffset() is None:
            raise ValueError("temporal validation end must be timezone-aware")
        if temporal_end_exclusive <= cutoff:
            raise ValueError("temporal validation end must be after cutoff")
    temporal_teams = tuple(temporal_validation_teams or calibration_teams)
    _validate_team_roles(
        calibration_teams,
        compartment_validation_teams,
        reference_teams,
        temporal_validation_teams=temporal_teams,
    )
    grouped: dict[str, list[Observation]] = {}
    for observation in observations:
        timestamp = observation.timestamp
        if timestamp.tzinfo is None or timestamp.utcoffset() is None:
            raise ValueError("observation timestamps must be timezone-aware")
        grouped.setdefault(observation.team, []).append(observation)
    for rows in grouped.values():
        rows.sort(key=lambda row: row.timestamp)

    calibration: list[Observation] = []
    temporal: list[Observation] = []
    cutoffs: dict[str, datetime] = {}
    for team in calibration_teams:
        rows = grouped.get(team, [])
        before = [row for row in rows if row.timestamp < cutoff]
        if not before:
            raise ValueError(f"no calibration observations before cutoff for team: {team}")
        calibration.extend(before)
        cutoffs[team] = cutoff
    for team in temporal_teams:
        rows = grouped.get(team, [])
        after = [
            row
            for row in rows
            if row.timestamp >= cutoff
            and (temporal_end_exclusive is None or row.timestamp < temporal_end_exclusive)
        ]
        if not after:
            raise ValueError(f"no temporal-validation observations at/after cutoff for team: {team}")
        temporal.extend(after)

    compartment: list[Observation] = []
    for team in compartment_validation_teams:
        if team not in grouped:
            raise ValueError(f"no observations found for held-out team: {team}")
        compartment.extend(grouped[team])
    reference: list[Observation] = []
    for team in reference_teams:
        if team not in grouped:
            raise ValueError(f"no observations found for reference team: {team}")
        reference.extend(grouped[team])

    return AGCSplit(
        calibration=tuple(calibration),
        temporal_validation=tuple(temporal),
        compartment_validation=tuple(compartment),
        reference=tuple(reference),
        cutoff_by_team=cutoffs,
    )
