"""Tests for power.py — a priori sample size, achieved power, and sensitivity.

Expected values are pinned to G*Power 3.1 canonical results so the script's
output is directly comparable to what reviewers expect authors to report.
"""

import json
import os
import subprocess
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import power

SCRIPT = os.path.join(HERE, 'power.py')


# --- a priori N: independent-samples t-test ---

def test_independent_t_medium_effect():
    # G*Power: d=0.5, alpha=.05, power=.80, two-tailed -> 64 per group, 128 total
    r = power.solve('independent-t', effect=0.5, alpha=0.05, power=0.8)
    assert r['n_per_group'] == 64
    assert r['n_total'] == 128
    assert r['effect_metric'] == 'cohen_d'


def test_independent_t_large_effect():
    # G*Power: d=0.8 -> 26 per group
    r = power.solve('independent-t', effect=0.8, alpha=0.05, power=0.8)
    assert r['n_per_group'] == 26


def test_independent_t_one_tailed():
    # G*Power: d=0.5, one-tailed -> 51 per group
    r = power.solve('independent-t', effect=0.5, alpha=0.05, power=0.8,
                    tails='one')
    assert r['n_per_group'] == 51


# --- a priori N: paired / one-sample t-test ---

def test_paired_t_medium_effect():
    # G*Power: dz=0.5, alpha=.05, power=.80, two-tailed -> n=34
    r = power.solve('paired-t', effect=0.5, alpha=0.05, power=0.8)
    assert r['n_total'] == 34


def test_paired_t_small_effect():
    # G*Power: dz=0.2 -> n=199
    r = power.solve('paired-t', effect=0.2, alpha=0.05, power=0.8)
    assert r['n_total'] == 199


# --- a priori N: one-way between-subjects ANOVA ---

def test_anova_three_groups():
    # G*Power: f=0.25, k=3, alpha=.05, power=.80 -> 53 per group, N=159
    r = power.solve('one-way-anova', effect=0.25, alpha=0.05, power=0.8,
                    groups=3)
    assert r['n_per_group'] == 53
    assert r['n_total'] == 159
    assert r['effect_metric'] == 'cohen_f'


def test_anova_requires_groups():
    with pytest.raises(ValueError):
        power.solve('one-way-anova', effect=0.25, alpha=0.05, power=0.8)


# --- a priori N: chi-square goodness of fit ---

def test_chi_square_medium_effect():
    # G*Power: w=0.3, df=1, alpha=.05, power=.80 -> N=88
    r = power.solve('chi-square', effect=0.3, alpha=0.05, power=0.8, df=1)
    assert r['n_total'] == 88
    assert r['effect_metric'] == 'cohen_w'


def test_chi_square_requires_df():
    with pytest.raises(ValueError):
        power.solve('chi-square', effect=0.3, alpha=0.05, power=0.8)


# --- achieved power for a given N ---

def test_achieved_power_independent_t():
    r = power.solve('independent-t', effect=0.5, alpha=0.05, n=64,
                    solve_for='power')
    assert r['power'] == pytest.approx(0.80, abs=0.01)
    assert r['n_per_group'] == 64


# --- sensitivity: minimal detectable effect ---

def test_sensitivity_independent_t():
    r = power.solve('independent-t', alpha=0.05, power=0.8, n=64,
                    solve_for='effect')
    assert r['effect_size'] == pytest.approx(0.50, abs=0.01)


# --- validation ---

def test_unknown_test_raises():
    with pytest.raises(ValueError):
        power.solve('three-way-manova', effect=0.5, alpha=0.05, power=0.8)


def test_solve_n_requires_effect():
    with pytest.raises(ValueError):
        power.solve('independent-t', alpha=0.05, power=0.8)


# --- CLI ---

def run_cli(*args):
    proc = subprocess.run([sys.executable, SCRIPT, *args],
                          capture_output=True, text=True)
    return proc.returncode, json.loads(proc.stdout)


def test_cli_independent_t():
    code, out = run_cli('--test', 'independent-t', '--effect', '0.5')
    assert code == 0
    assert out['n_per_group'] == 64
    assert out['alpha'] == 0.05
    assert out['power'] == 0.8


def test_cli_anova():
    code, out = run_cli('--test', 'one-way-anova', '--effect', '0.25',
                        '--groups', '3')
    assert code == 0
    assert out['n_total'] == 159


def test_cli_error_is_json():
    code, out = run_cli('--test', 'nope', '--effect', '0.5')
    assert code == 1
    assert 'error' in out


def test_achieved_power_anova_reads_n_per_group():
    # A priori: f=0.25, 3 groups -> 53 per group. The same design must report power 0.80.
    r = power.solve('one-way-anova', effect=0.25, alpha=0.05, n=53, groups=3,
                    solve_for='power')
    assert r['power'] == pytest.approx(0.80, abs=0.01)
    assert r['n_per_group'] == 53
    assert r['n_total'] == 159


def test_sensitivity_anova_reads_n_per_group():
    r = power.solve('one-way-anova', alpha=0.05, power=0.8, n=53, groups=3,
                    solve_for='effect')
    assert r['effect_size'] == pytest.approx(0.25, abs=0.005)


def test_power_mode_anova_requires_groups():
    with pytest.raises(ValueError):
        power.solve('one-way-anova', effect=0.25, n=53, solve_for='power')
