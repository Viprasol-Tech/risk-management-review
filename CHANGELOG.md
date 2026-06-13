# Changelog

All notable changes to this project are documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-06-13

### Added
- Initial release of the **risk-management-review** Agent Skill.
- `skill.md` methodology with a 9-step workflow: intake & scope, loss
  distribution & metrics, risk-adjusted return, position sizing review,
  concentration / correlation / leverage, stress-test catalog, risk-of-ruin,
  red-flag scan, and a structured output format with a verdict banner.
- **Full risk dashboard** — σ, downside deviation σ_d, max drawdown + duration,
  Ulcer Index, Sharpe, Sortino, Calmar, Ulcer Performance Index (Martin ratio),
  VaR_95, ES_97.5, with formulas the user can re-run.
- **Position sizing engine** — Kelly `f* = (μ − r) / σ²` with the half-Kelly
  default, volatility targeting `notional_i = target_vol × NAV / σ_i`,
  Optimal f (Vince), and risk parity with its crisis-correlation caveat.
- **Concentration / correlation / leverage caps** — 5–10% single-name,
  top-3 > 40% NAV flag, factor/sector caps, ρ → 1 stress, gross > 2× elevated /
  > 3× without stops flag / > 4× institutional, % of ADV liquidity check.
- **Stress-test catalog** — 1987-Oct, 2008-Sep–Nov, 2020-Mar COVID, 2022 bond
  rout, 2023-Mar SVB, +1σ vol shock, -10% equity / +200bp rates instant,
  correlation → 1, 50% liquidity haircut, plus a mandatory **reverse stress
  test** ("what move kills the book?").
- **Risk-of-ruin asymmetry** — explicit recovery math `1 / (1 − d) − 1`
  (`-50% → +100%`, `-80% → +400%`), with explicit triggers for when to compute
  ruin probability.
- **Red-flag scan** — Sharpe > 3 on non-HFT, single-name > 10–15%, top-3 > 40%,
  MDD < 5% on 6+ months live, gross > 3× without stops, gut-feel sizing,
  Sortino << Sharpe, parametric-normal VaR on fat tails, no drawdown duration.
- Verdict banners: ✅ WITHIN RISK POLICY / 🟡 CAUTION / 🟠 OVER-RISK /
  ⛔ LIKELY-RUIN PATH.
- Two worked example reports: a single-position sizing review (full and
  half-Kelly with the single-name cap binding) and a multi-asset portfolio
  review (concentration + embedded leverage + short-vol tail).
- "Educational risk-management guidance, not financial advice" disclaimer in
  both `skill.md` and `README.md`.
- CI validator (`scripts/validate_skill.py`) and GitHub Actions workflow
  (`.github/workflows/validate.yml`).

[1.0.0]: https://github.com/Viprasol-Tech/risk-management-review/releases/tag/v1.0.0
