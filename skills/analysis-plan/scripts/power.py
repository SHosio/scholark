"""Power and sample-size calculator for the analysis-plan skill.

Computes a priori sample size, achieved power, or minimal detectable effect
(sensitivity) via statsmodels. Results match G*Power 3.1 conventions: group
sizes are rounded up per group, and effect metrics follow the same families
(Cohen's d, dz, f, w). Outputs JSON.

Supported tests:
  independent-t   two independent groups, effect = Cohen's d
  paired-t        paired samples or one-sample, effect = Cohen's dz
  one-way-anova   between-subjects one-way ANOVA, effect = Cohen's f (needs --groups)
  chi-square      goodness of fit / contingency, effect = Cohen's w (needs --df)

Usage:
  python3 power.py --test independent-t --effect 0.5 [--alpha 0.05] [--power 0.8]
  python3 power.py --test one-way-anova --effect 0.25 --groups 3
  python3 power.py --test independent-t --effect 0.5 --n 64 --solve power
  python3 power.py --test independent-t --n 64 --solve effect

Exit codes: 0 success, 1 usage error, 2 statsmodels not installed.

Note: post hoc "observed power" computed from the observed effect size of
collected data is uninformative (it is a transformation of the p-value).
The power solve mode here is for planning with a hypothesized effect size.
"""

import argparse
import json
import math
import sys

EFFECT_METRIC = {
    'independent-t': 'cohen_d',
    'paired-t': 'cohen_dz',
    'one-way-anova': 'cohen_f',
    'chi-square': 'cohen_w',
}


def _solver(test):
    from statsmodels.stats.power import (
        TTestIndPower, TTestPower, FTestAnovaPower, GofChisquarePower,
    )
    return {
        'independent-t': TTestIndPower(),
        'paired-t': TTestPower(),
        'one-way-anova': FTestAnovaPower(),
        'chi-square': GofChisquarePower(),
    }[test]


def solve(test, effect=None, alpha=0.05, power=0.8, n=None,
          groups=None, df=None, tails='two', solve_for='n'):
    """Solve for sample size, power, or effect size. Returns a dict.

    n is per-group for independent-t and one-way-anova, total for
    paired-t and chi-square (matching how each test is planned).
    """
    if test not in EFFECT_METRIC:
        raise ValueError(f'unknown test: {test}. '
                         f'Supported: {", ".join(EFFECT_METRIC)}')
    if solve_for not in ('n', 'power', 'effect'):
        raise ValueError(f'unknown solve target: {solve_for}')
    if solve_for != 'effect' and effect is None:
        raise ValueError('--effect is required unless solving for effect')
    if solve_for != 'n' and n is None:
        raise ValueError('--n is required when solving for power or effect')
    if test == 'one-way-anova' and not groups:
        raise ValueError('--groups is required for one-way-anova')
    if test == 'chi-square' and not df:
        raise ValueError('--df is required for chi-square')
    if tails not in ('one', 'two'):
        raise ValueError("--tails must be 'one' or 'two'")

    alternative = 'two-sided' if tails == 'two' else 'larger'
    solver = _solver(test)

    kwargs = {'alpha': alpha}
    if test == 'one-way-anova':
        kwargs['k_groups'] = groups
    elif test == 'chi-square':
        kwargs['n_bins'] = df + 1
    elif test in ('independent-t', 'paired-t'):
        kwargs['alternative'] = alternative

    result = {
        'test': test,
        'solve_for': solve_for,
        'effect_metric': EFFECT_METRIC[test],
        'alpha': alpha,
        'allocation': '1:1 (equal group sizes)'
        if test in ('independent-t', 'one-way-anova') else None,
    }
    if test in ('independent-t', 'paired-t'):
        result['tails'] = tails
    if test == 'one-way-anova':
        result['groups'] = groups
    if test == 'chi-square':
        result['df'] = df

    # TTestIndPower names its sample-size argument nobs1 (per group,
    # with ratio=1.0); the other solvers use nobs.
    nobs_key = 'nobs1' if test == 'independent-t' else 'nobs'
    # FTestAnovaPower takes the total sample size as nobs, while --n is per
    # group for ANOVA, so convert before the power and effect solves.
    nobs = n * groups if (test == 'one-way-anova' and n is not None) else n

    if solve_for == 'n':
        raw = solver.solve_power(effect_size=effect, power=power,
                                 **{nobs_key: None}, **kwargs)
        # statsmodels returns total N for ANOVA, per-group for independent-t,
        # total for paired-t and chi-square. Normalize with per-group ceiling
        # (the G*Power convention).
        if test == 'one-way-anova':
            per_group = math.ceil(raw / groups)
            result.update(n_per_group=per_group, n_total=per_group * groups)
        elif test == 'independent-t':
            per_group = math.ceil(raw)
            result.update(n_per_group=per_group, n_total=per_group * 2)
        else:
            result.update(n_total=math.ceil(raw))
        result.update(effect_size=effect, power=power)
    elif solve_for == 'power':
        achieved = solver.solve_power(effect_size=effect, power=None,
                                      **{nobs_key: nobs}, **kwargs)
        result.update(effect_size=effect, power=round(float(achieved), 4))
        _attach_n(result, test, n, groups)
    else:  # sensitivity: minimal detectable effect
        detectable = solver.solve_power(effect_size=None, power=power,
                                        **{nobs_key: nobs}, **kwargs)
        result.update(effect_size=round(float(detectable), 4), power=power)
        _attach_n(result, test, n, groups)

    return {k: v for k, v in result.items() if v is not None}


def _attach_n(result, test, n, groups):
    if test == 'independent-t':
        result.update(n_per_group=n, n_total=n * 2)
    elif test == 'one-way-anova':
        result.update(n_per_group=n, n_total=n * groups)
    else:
        result.update(n_total=n)


def main(argv):
    parser = argparse.ArgumentParser(add_help=True)
    parser.add_argument('--test', required=True)
    parser.add_argument('--effect', type=float)
    parser.add_argument('--alpha', type=float, default=0.05)
    parser.add_argument('--power', type=float, default=0.8)
    parser.add_argument('--n', type=int,
                        help='per group for independent-t/one-way-anova, '
                             'total for paired-t/chi-square')
    parser.add_argument('--groups', type=int)
    parser.add_argument('--df', type=int)
    parser.add_argument('--tails', default='two', choices=['one', 'two'])
    parser.add_argument('--solve', default='n',
                        choices=['n', 'power', 'effect'], dest='solve_for')
    try:
        args = parser.parse_args(argv[1:])
    except SystemExit:
        print(json.dumps({'error': 'invalid arguments; see --help'}))
        return 1
    try:
        result = solve(args.test, effect=args.effect, alpha=args.alpha,
                       power=args.power, n=args.n, groups=args.groups,
                       df=args.df, tails=args.tails, solve_for=args.solve_for)
    except ValueError as e:
        print(json.dumps({'error': str(e)}))
        return 1
    except ImportError:
        print(json.dumps({'error': 'statsmodels not installed'}))
        return 2
    print(json.dumps(result))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
