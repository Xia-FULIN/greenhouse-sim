"""Regression tests for the observed-input AGC lettuce transfer protocol."""
from datetime import datetime

from openpyxl import Workbook
import pytest

from tools.agc_lettuce_transfer_candidate import load_end, load_plot, predict, scores, train


def write_crop(path, fresh=(100, 200), dry=(5, None)):
    book = Workbook()
    harvest = book.active
    harvest.title = "Final Harvest"
    harvest.append(["Date of Harvest:", datetime(2022, 2, 4)])
    harvest.append(["Plant Number", "Side", "Tipburn", "Fresh Weight", "Height", "Width", "Dry"])
    for i, (wet, d) in enumerate(zip(fresh, dry), 1):
        harvest.append([i, "L", 1, wet, None, None, d])
    # Small rows are filtered identically to the existing product metric.
    harvest.append([len(fresh) + 1, "R", 0, 8, None, None, 1])
    density = book.create_sheet("Plant Density")
    density.append(["Date", "Plant Density"])
    density.append([datetime(2022, 2, 3), 45])
    book.save(path)


def write_climate(path):
    book = Workbook()
    climate = book.active
    climate.append(["Date", "Tair", "Rhair", "PARin", "PARin_sigrow", "CO2air"])
    # Synthetic fixture separates pre-planting, pre-harvest, and harvest day.
    climate.append([datetime(2022, 2, 2, 23, 55), 20, 70, 199, None, 510])
    climate.append([datetime(2022, 2, 3), 20, 70, 100, None, 510])
    climate.append([datetime(2022, 2, 3, 0, 5), 20, 70, None, 110, 510])
    climate.append([datetime(2022, 2, 3, 0, 10), 20, 70, 120, None, None])
    climate.append([datetime(2022, 2, 4), 20, 70, 199, None, 510])
    book.save(path)


def test_dry_fraction_uses_only_matched_heads(tmp_path):
    filename = tmp_path / "GreenhouseCrop.xlsx"
    write_crop(filename, fresh=(100, 200, 300), dry=(5, None, 12))
    end = load_end(filename)
    assert (end.fresh_n, end.paired_n, end.fresh) == (3, 2, 200)
    assert end.dm == pytest.approx((5 + 12) / (100 + 300))


def test_trace_and_predictions_independent_of_target_terminal_weights(tmp_path):
    crop = tmp_path / "GreenhouseCrop.xlsx"
    climate = tmp_path / "GreenhouseClimate.xlsx"
    write_crop(crop)
    write_climate(climate)
    initial = load_plot(climate, "winter", include_harvest_day=False)
    # Fit the same separate (synthetic) source observations both times.
    fit = train(initial)
    before = predict(initial.trace, fit)
    assert [row[1] for row in initial.trace] == [100, 110]
    assert [row[4] for row in initial.trace] == [45, 45]
    assert initial.secondary_par_rows == 1
    assert initial.raw_missing == 1
    assert len(load_plot(climate, "winter", include_harvest_day=True).trace) == 3

    write_crop(crop, fresh=(425, 500), dry=(14, 21))
    relabelled = load_plot(climate, "winter", include_harvest_day=False)
    assert relabelled.trace == initial.trace
    assert relabelled.end.fresh != initial.end.fresh
    assert relabelled.end.dm != initial.end.dm
    assert predict(relabelled.trace, fit) == before
    method = "ref_dry_bounded_dm"
    assert scores([(before[method][0], relabelled.end.fresh)]) != scores([(before[method][0], initial.end.fresh)])