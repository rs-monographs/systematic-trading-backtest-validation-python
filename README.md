<p align="center">
  <img src="assets/social-preview.svg" alt="Systematic Trading Validation, Order Flow & Crypto Perpetuals — Verified Python Companion Lab" width="100%" />
</p>

# Systematic Trading Validation, Order Flow & Crypto Perpetuals — Verified Python & Colab Laboratories

[![Verify Companion Scripts](https://github.com/rs-monographs/systematic-trading-backtest-validation-python/actions/workflows/verify.yml/badge.svg)](https://github.com/rs-monographs/systematic-trading-backtest-validation-python/actions/workflows/verify.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Code License: MIT](https://img.shields.io/badge/code%20license-MIT-10B981.svg)](LICENSE)
[![Open Track](https://img.shields.io/badge/Open%20Track-RS%20Monographs-C2410C.svg)](https://rsmonographs.com/tracks/systematic-trading-validation-perps?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=hero-track)
[![Free 20% Sample PDF](https://img.shields.io/badge/Free%20Sample-212%20Pages%20PDF-0F172A.svg)](https://pub-a3680ffc9dfd476eb20651b1e4551ddb.r2.dev/samples/systematic-trading-backtest-validation-anti-overfitting_sample_20pct.pdf)

> **Deflated Sharpe Ratio, Purged Cross-Validation, cointegration half-life, perpetual funding mechanics, cross-margin liquidation math, Kyle's lambda, and MinBTL.**

Most published trading backtests are false discoveries produced by unadjusted multiple testing and time-series leakage. This track equips quantitative researchers with rigorous validation tools (DSR, CPCV, MinBTL), exact cointegration dynamics, order-book price-impact models, and perpetual futures carry/liquidation formulas.

- **Domain:** Quantitative Finance & Derivatives
- **Target Audience:** Systematic portfolio managers, quantitative researchers, crypto derivatives engineers, and algorithmic execution developers.
- **Prerequisites:** Statistical inference, time-series stationarity, linear regression, and futures margin mechanics.
- **Full Open Curriculum (8 Free Lectures):** [Read on RS Monographs](https://rsmonographs.com/tracks/systematic-trading-validation-perps?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=hero-track)
- **Zero-Login Interactive Browser Simulators:** [Launch Interactive Labs](https://rsmonographs.com/labs?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=hero-labs)

---

## Quick Start (Run & Verify Locally)

```bash
git clone https://github.com/rs-monographs/systematic-trading-backtest-validation-python.git
cd systematic-trading-backtest-validation-python
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt pytest
pytest -v
```

Run any individual verification script directly:

```bash
python scripts/deflated-sharpe-ratio-multiple-testing-python.py
```

---

## 8 Executable Python Laboratories & Colab Notebooks

| # | Topic & Mathematical Derivation | Python Script | Google Colab | Open Lecture & Simulator |
|---:|---|---|---|---|
| 01 | **Deflated Sharpe Ratio (DSR): Adjusting Backtest Sharpe for Multiple Testing** | [`deflated-sharpe-ratio-multiple-testing-python.py`](scripts/deflated-sharpe-ratio-multiple-testing-python.py) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rs-monographs/systematic-trading-backtest-validation-python/blob/main/notebooks/deflated-sharpe-ratio-multiple-testing-python.ipynb) | [Open Lecture](https://rsmonographs.com/learn/deflated-sharpe-ratio-multiple-testing-python?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=table-lecture) · [Simulator](https://rsmonographs.com/labs/deflated-sharpe-overfitting?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=table-lab) |
| 02 | **Combinatorial Purged Cross-Validation (CPCV) & Embargoing Against Leakage** | [`purged-cross-validation-embargo-financial-ml.py`](scripts/purged-cross-validation-embargo-financial-ml.py) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rs-monographs/systematic-trading-backtest-validation-python/blob/main/notebooks/purged-cross-validation-embargo-financial-ml.ipynb) | [Open Lecture](https://rsmonographs.com/learn/purged-cross-validation-embargo-financial-ml?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=table-lecture) · [Simulator](https://rsmonographs.com/labs/ml-confusion-matrix-entropy?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=table-lab) |
| 03 | **Cointegration vs. Correlation in Pairs Trading: Ornstein-Uhlenbeck Half-Life** | [`pairs-trading-cointegration-ou-half-life.py`](scripts/pairs-trading-cointegration-ou-half-life.py) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rs-monographs/systematic-trading-backtest-validation-python/blob/main/notebooks/pairs-trading-cointegration-ou-half-life.ipynb) | [Open Lecture](https://rsmonographs.com/learn/pairs-trading-cointegration-ou-half-life?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=table-lecture) · [Simulator](https://rsmonographs.com/labs/pairs-trading-cointegration?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=table-lab) |
| 04 | **Crypto Perpetual Futures Funding Rate Mechanics: Premium Index, Clamp & Carry** | [`crypto-perpetual-futures-funding-rate-mathematics.py`](scripts/crypto-perpetual-futures-funding-rate-mathematics.py) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rs-monographs/systematic-trading-backtest-validation-python/blob/main/notebooks/crypto-perpetual-futures-funding-rate-mathematics.ipynb) | [Open Lecture](https://rsmonographs.com/learn/crypto-perpetual-futures-funding-rate-mathematics?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=table-lecture) · [Simulator](https://rsmonographs.com/labs/perpetual-funding-rate?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=table-lab) |
| 05 | **Cross-Margin Liquidation Price & Auto-Deleveraging (ADL) Math on Perpetuals** | [`perpetual-futures-liquidation-price-cross-margin.py`](scripts/perpetual-futures-liquidation-price-cross-margin.py) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rs-monographs/systematic-trading-backtest-validation-python/blob/main/notebooks/perpetual-futures-liquidation-price-cross-margin.ipynb) | [Open Lecture](https://rsmonographs.com/learn/perpetual-futures-liquidation-price-cross-margin?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=table-lecture) · [Simulator](https://rsmonographs.com/labs/perpetual-funding-rate?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=table-lab) |
| 06 | **Order Book Imbalance (OBI), Kyle's Lambda & Short-Horizon Price Impact** | [`order-book-imbalance-kyles-lambda-microstructure.py`](scripts/order-book-imbalance-kyles-lambda-microstructure.py) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rs-monographs/systematic-trading-backtest-validation-python/blob/main/notebooks/order-book-imbalance-kyles-lambda-microstructure.ipynb) | [Open Lecture](https://rsmonographs.com/learn/order-book-imbalance-kyles-lambda-microstructure?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=table-lecture) · [Simulator](https://rsmonographs.com/labs/pairs-trading-cointegration?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=table-lab) |
| 07 | **Footprint Delta Absorption & Auction Market Theory: Statistical Testing vs. Noise** | [`footprint-delta-absorption-statistical-testing.py`](scripts/footprint-delta-absorption-statistical-testing.py) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rs-monographs/systematic-trading-backtest-validation-python/blob/main/notebooks/footprint-delta-absorption-statistical-testing.ipynb) | [Open Lecture](https://rsmonographs.com/learn/footprint-delta-absorption-statistical-testing?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=table-lecture) · [Simulator](https://rsmonographs.com/labs/hypothesis-testing-t-z-chi2?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=table-lab) |
| 08 | **Minimum Backtest Length (MinBTL) Formula: Years Needed to Reject False Strategies** | [`minimum-backtest-length-minbtl-derivation.py`](scripts/minimum-backtest-length-minbtl-derivation.py) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rs-monographs/systematic-trading-backtest-validation-python/blob/main/notebooks/minimum-backtest-length-minbtl-derivation.ipynb) | [Open Lecture](https://rsmonographs.com/learn/minimum-backtest-length-minbtl-derivation?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=table-lecture) · [Simulator](https://rsmonographs.com/labs/deflated-sharpe-overfitting?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=table-lab) |

### Featured Interactive Browser Labs (Zero Login)

- [`/labs/deflated-sharpe-overfitting`](https://rsmonographs.com/labs/deflated-sharpe-overfitting?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=featured-lab)
- [`/labs/pairs-trading-cointegration`](https://rsmonographs.com/labs/pairs-trading-cointegration?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=featured-lab)
- [`/labs/perpetual-funding-rate`](https://rsmonographs.com/labs/perpetual-funding-rate?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=featured-lab)
- [`/labs/ml-confusion-matrix-entropy`](https://rsmonographs.com/labs/ml-confusion-matrix-entropy?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=featured-lab)

---

## Canonical Formulas, Proofs & Desk Failure Modes

### 1. Deflated Sharpe Ratio (DSR): Adjusting Backtest Sharpe for Multiple Testing

The Deflated Sharpe Ratio (DSR) generalizes the Probabilistic Sharpe Ratio by replacing a zero benchmark with the expected maximum Sharpe ratio SR_0 generated by N independent backtest trials. Accounting for sample length T, skewness gamma_3, and raw kurtosis gamma_4, DSR outputs the probability that a strategy's true Sharpe ratio exceeds the multiple-testing selection hurdle.

$$\widehat{\mathrm{DSR}} = \Phi\!\left(\frac{(\widehat{\mathrm{SR}} - \widehat{\mathrm{SR}}_0)\sqrt{T - 1}}{\sqrt{1 - \hat{\gamma}_3 \widehat{\mathrm{SR}} + \frac{\hat{\gamma}_4 - 1}{4}\widehat{\mathrm{SR}}^2}}\right)$$

- **Verified Script:** [`scripts/deflated-sharpe-ratio-multiple-testing-python.py`](scripts/deflated-sharpe-ratio-multiple-testing-python.py) · **Interactive Notebook:** [Open in Google Colab](https://colab.research.google.com/github/rs-monographs/systematic-trading-backtest-validation-python/blob/main/notebooks/deflated-sharpe-ratio-multiple-testing-python.ipynb)
- **Full Derivation & Proof:** [Read Open Lecture](https://rsmonographs.com/learn/deflated-sharpe-ratio-multiple-testing-python?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=table-lecture) · **Browser Lab:** [Simulator](https://rsmonographs.com/labs/deflated-sharpe-overfitting?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=table-lab)
- **Common Failure Mode:** *Annualized Sharpe can be entered directly into the DSR formula* → Inflates the kurtosis term by 252x (for daily data), severely distorting DSR

### 2. Combinatorial Purged Cross-Validation (CPCV) & Embargoing Against Leakage

Standard K-fold cross-validation leaks future information in financial time series because multi-bar labels overlap across train-test boundaries and features remain serially correlated. Combinatorial Purged Cross-Validation (CPCV) purges every training observation whose label horizon overlaps a test block, applies a post-test embargo buffer, and recombines C(N,k) splits into C(N-1,k-1) complete out-of-sample backtest paths.

$$N_{\mathrm{splits}} = \binom{N}{k}, \qquad \phi[N, k] = \frac{k}{N}\binom{N}{k} = \binom{N - 1}{k - 1}$$

- **Verified Script:** [`scripts/purged-cross-validation-embargo-financial-ml.py`](scripts/purged-cross-validation-embargo-financial-ml.py) · **Interactive Notebook:** [Open in Google Colab](https://colab.research.google.com/github/rs-monographs/systematic-trading-backtest-validation-python/blob/main/notebooks/purged-cross-validation-embargo-financial-ml.ipynb)
- **Full Derivation & Proof:** [Read Open Lecture](https://rsmonographs.com/learn/purged-cross-validation-embargo-financial-ml?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=table-lecture) · **Browser Lab:** [Simulator](https://rsmonographs.com/labs/ml-confusion-matrix-entropy?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=table-lab)
- **Common Failure Mode:** *Feature preprocessing (scaling, PCA, neutralization) is performed inside each CPCV fold* → Future volatility and regime means leak into training folds despite purging and embargoing

### 3. Cointegration vs. Correlation in Pairs Trading: Ornstein-Uhlenbeck Half-Life

High return correlation does not guarantee mean reversion between asset prices: two correlated random walks can drift apart permanently. Pairs trading requires cointegration—a stationary linear combination X_t = Y_t - gamma Z_t modeled as an Ornstein-Uhlenbeck process whose exact discrete-to-continuous mean-reversion half-life is t_{1/2} = -ln(2) / ln(1 + beta_hat).

$$dX_t = \theta(\mu - X_t)\,dt + \sigma\,dW_t, \qquad t_{1/2} = \frac{\ln 2}{\theta} = -\frac{\ln 2}{\ln(1 + \hat{\beta})}$$

- **Verified Script:** [`scripts/pairs-trading-cointegration-ou-half-life.py`](scripts/pairs-trading-cointegration-ou-half-life.py) · **Interactive Notebook:** [Open in Google Colab](https://colab.research.google.com/github/rs-monographs/systematic-trading-backtest-validation-python/blob/main/notebooks/pairs-trading-cointegration-ou-half-life.ipynb)
- **Full Derivation & Proof:** [Read Open Lecture](https://rsmonographs.com/learn/pairs-trading-cointegration-ou-half-life?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=table-lecture) · **Browser Lab:** [Simulator](https://rsmonographs.com/labs/pairs-trading-cointegration?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=table-lab)
- **Common Failure Mode:** *Hedge ratio gamma estimated once remains valid out-of-sample* → Static hedge ratios accumulate directional market exposure and break stationarity

### 4. Crypto Perpetual Futures Funding Rate Mechanics: Premium Index, Clamp & Carry

Crypto perpetual futures replace expiry settlement with periodic peer-to-peer funding payments that anchor perpetual mark prices to spot index prices. The exchange funding rate equals F_t = P_t + clamp(I - P_t, -delta, +delta), creating a flat baseline plateau at I = 0.01% per 8 hours whenever the TWAP premium index P_t stays inside [-0.04%, +0.06%].

$$F_t = P_t + \operatorname{clamp}\!\left(I - P_t,\; -\delta,\; +\delta\right), \qquad \mathrm{CF}_t = -\,Q \cdot S_{\mathrm{mark}, t} \cdot F_t$$

- **Verified Script:** [`scripts/crypto-perpetual-futures-funding-rate-mathematics.py`](scripts/crypto-perpetual-futures-funding-rate-mathematics.py) · **Interactive Notebook:** [Open in Google Colab](https://colab.research.google.com/github/rs-monographs/systematic-trading-backtest-validation-python/blob/main/notebooks/crypto-perpetual-futures-funding-rate-mathematics.ipynb)
- **Full Derivation & Proof:** [Read Open Lecture](https://rsmonographs.com/learn/crypto-perpetual-futures-funding-rate-mathematics?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=table-lecture) · **Browser Lab:** [Simulator](https://rsmonographs.com/labs/perpetual-funding-rate?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=table-lab)
- **Common Failure Mode:** *Funding stays positive long enough to amortize entry and exit trading fees* → Cash-and-carry traders pay round-trip taker fees and immediately eat negative funding

### 5. Cross-Margin Liquidation Price & Auto-Deleveraging (ADL) Math on Perpetuals

On linear USDT-margined perpetuals, liquidation triggers when cross-margin equity falls to the tiered maintenance margin requirement—strictly before zero equity (bankruptcy). For a long position of size Q entered at P_0 with effective wallet equity W_eff and maintenance rate m_maint, the exact liquidation price is P_liq = (Q*P_0 - W_eff) / (Q*(1 - m_maint)).

$$P_{\mathrm{liq}}^{\mathrm{long}} = \frac{Q P_0 - W_{\mathrm{eff}}}{Q\,(1 - m_{\mathrm{maint}})}, \qquad P_{\mathrm{liq}}^{\mathrm{short}} = \frac{Q P_0 + W_{\mathrm{eff}}}{Q\,(1 + m_{\mathrm{maint}})}$$

- **Verified Script:** [`scripts/perpetual-futures-liquidation-price-cross-margin.py`](scripts/perpetual-futures-liquidation-price-cross-margin.py) · **Interactive Notebook:** [Open in Google Colab](https://colab.research.google.com/github/rs-monographs/systematic-trading-backtest-validation-python/blob/main/notebooks/perpetual-futures-liquidation-price-cross-margin.ipynb)
- **Full Derivation & Proof:** [Read Open Lecture](https://rsmonographs.com/learn/perpetual-futures-liquidation-price-cross-margin?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=table-lecture) · **Browser Lab:** [Simulator](https://rsmonographs.com/labs/perpetual-funding-rate?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=table-lab)
- **Common Failure Mode:** *Liquidation occurs only when 100% of initial margin is lost* → Large positions face unexpected early liquidation well above naive 1/L distance

### 6. Order Book Imbalance (OBI), Kyle's Lambda & Short-Horizon Price Impact

Order Book Imbalance (OBI = (V_b - V_a)/(V_b + V_a)) predicts sub-second mid-price drift, while Kyle's Lambda quantifies permanent price impact per unit of signed order flow via Delta P = lambda * Q. In Kyle's (1985) strategic equilibrium, rational market makers set lambda = sigma_v / (2 sigma_u), scaling inversely with uninformed liquidity depth.

$$\mathrm{OBI}_t = \frac{V_t^b - V_t^a}{V_t^b + V_t^a}, \qquad \Delta P_t = \lambda\,Q_t + \varepsilon_t, \qquad \lambda = \frac{\sigma_v}{2\sigma_u}$$

- **Verified Script:** [`scripts/order-book-imbalance-kyles-lambda-microstructure.py`](scripts/order-book-imbalance-kyles-lambda-microstructure.py) · **Interactive Notebook:** [Open in Google Colab](https://colab.research.google.com/github/rs-monographs/systematic-trading-backtest-validation-python/blob/main/notebooks/order-book-imbalance-kyles-lambda-microstructure.ipynb)
- **Full Derivation & Proof:** [Read Open Lecture](https://rsmonographs.com/learn/order-book-imbalance-kyles-lambda-microstructure?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=table-lecture) · **Browser Lab:** [Simulator](https://rsmonographs.com/labs/pairs-trading-cointegration?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=table-lab)
- **Common Failure Mode:** *Price impact is linear in order size Q for arbitrarily large meta-orders* → Linear Kyle extrapolation severely overestimates impact of huge institutional orders while underestimating small-order convexity

### 7. Footprint Delta Absorption & Auction Market Theory: Statistical Testing vs. Noise

Footprint delta absorption occurs when aggressive market orders (large |Delta_t| = |V_buy - V_sell|) fail to move price across a level, signaling passive iceberg liquidity. Because discretionary chart scanning suffers severe selection bias, testing absorption requires an objective rule (|Z_Delta| > z_c with small |Delta P_t|), Welch's unequal-variance t-test, and Bonferroni/BH multiple-testing adjustment.

$$\Delta_t = V_t^{\mathrm{buy}} - V_t^{\mathrm{sell}}, \qquad t_{\mathrm{Welch}} = \frac{\bar{r}_{\mathrm{abs}} - \bar{r}_0}{\sqrt{\frac{s_{\mathrm{abs}}^2}{n_{\mathrm{abs}}} + \frac{s_0^2}{n_0}}}$$

- **Verified Script:** [`scripts/footprint-delta-absorption-statistical-testing.py`](scripts/footprint-delta-absorption-statistical-testing.py) · **Interactive Notebook:** [Open in Google Colab](https://colab.research.google.com/github/rs-monographs/systematic-trading-backtest-validation-python/blob/main/notebooks/footprint-delta-absorption-statistical-testing.ipynb)
- **Full Derivation & Proof:** [Read Open Lecture](https://rsmonographs.com/learn/footprint-delta-absorption-statistical-testing?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=table-lecture) · **Browser Lab:** [Simulator](https://rsmonographs.com/labs/hypothesis-testing-t-z-chi2?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=table-lab)
- **Common Failure Mode:** *Detected absorption events are statistically independent* → Counting clustered bars as separate observations inflates effective sample size and t-statistics

### 8. Minimum Backtest Length (MinBTL) Formula: Years Needed to Reject False Strategies

The Minimum Backtest Length (MinBTL) formula determines the minimum number of years of historical data required to avoid selecting a false strategy with target annualized Sharpe SR* after running N independent trials. Under Gaussian i.i.d. returns, MinBTL is tightly bounded above by 2*ln(N) / (SR*)^2, proving that running more trials demands exponentially longer history or higher Sharpe hurdles.

$$\mathrm{MinBTL} < \frac{2\ln N}{\left(\mathrm{SR}^*\right)^2}, \qquad \mathrm{MinBTL}_{\mathrm{exact}} = \left(\frac{(1 - \gamma)\Phi^{-1}\!\left(1 - \frac{1}{N}\right) + \gamma\,\Phi^{-1}\!\left(1 - \frac{1}{Ne}\right)}{\mathrm{SR}^*}\right)^2$$

- **Verified Script:** [`scripts/minimum-backtest-length-minbtl-derivation.py`](scripts/minimum-backtest-length-minbtl-derivation.py) · **Interactive Notebook:** [Open in Google Colab](https://colab.research.google.com/github/rs-monographs/systematic-trading-backtest-validation-python/blob/main/notebooks/minimum-backtest-length-minbtl-derivation.ipynb)
- **Full Derivation & Proof:** [Read Open Lecture](https://rsmonographs.com/learn/minimum-backtest-length-minbtl-derivation?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=table-lecture) · **Browser Lab:** [Simulator](https://rsmonographs.com/labs/deflated-sharpe-overfitting?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=table-lab)
- **Common Failure Mode:** *Switching to intraday 1-minute bars reduces required backtest years* → Deploying strategies tested on 6 months of 1-minute data leads to rapid live decay


---

## Companion Treatise (Full Reference Monograph)

<table>
  <tr>
    <td width="190" valign="top">
      <a href="https://rsmonographs.com/monographs/systematic-trading-backtest-validation-anti-overfitting?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=monograph-page">
        <img src="https://rsmonographs.com/media/flow/covers/systematic-trading-backtest-validation-anti-overfitting.webp" alt="Systematic Trading & Quantitative Backtest Validation Cover" width="175" />
      </a>
    </td>
    <td valign="top">
      <h3><a href="https://rsmonographs.com/monographs/systematic-trading-backtest-validation-anti-overfitting?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=monograph-page">Systematic Trading & Quantitative Backtest Validation</a></h3>
      <p><em>Data Hygiene, Walk-Forward Analysis, Purged Cross-Validation, Deflated Sharpe Ratio, Execution Realism & Alpha Decay in Python</em></p>
      <ul>
        <li><strong>Scope:</strong> 1029 typeset pages · 254+ step-by-step worked problems · 105+ native vector SVG diagrams</li>
        <li><strong>Formats:</strong> Dual Swiss Paper Light &amp; Carbon Obsidian OLED Dark PDFs (KaTeX + verified SciPy/SymPy math)</li>
        <li><strong>Free Proof of Rigor:</strong> <a href="https://pub-a3680ffc9dfd476eb20651b1e4551ddb.r2.dev/samples/systematic-trading-backtest-validation-anti-overfitting_sample_20pct.pdf">Download Free 20% Sample PDF (212 pages)</a> — no login required</li>
        <li><strong>Discount &amp; L&amp;D Reimbursement:</strong> 15% off with `LAUNCH15` (20% off for students/researchers with `ACADEMIC20`). Automatic VAT/tax receipts issued at checkout for corporate L&amp;D / study-budget reimbursement.</li>
      </ul>
      <p><strong>Links:</strong> [Inspect Look Inside & Ch. 1](https://rsmonographs.com/monographs/systematic-trading-backtest-validation-anti-overfitting?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=monograph-page) · [Download Free 20% Sample PDF (212 pp.)](https://pub-a3680ffc9dfd476eb20651b1e4551ddb.r2.dev/samples/systematic-trading-backtest-validation-anti-overfitting_sample_20pct.pdf) · [Digital Edition ($69) on Gumroad](https://gum.co/aicomu?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=checkout-gumroad)</p>
    </td>
  </tr>
</table>

### Related Monographs in This Curriculum

- **[Crypto Perpetual Futures, Funding Rates & On-Chain Liquidity](https://rsmonographs.com/monographs/crypto-perpetual-futures-funding-onchain-liquidity?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=secondary-monograph)** — 1010 pp. · 261+ worked problems · [Free 20% Sample PDF](https://pub-a3680ffc9dfd476eb20651b1e4551ddb.r2.dev/samples/crypto-perpetual-futures-funding-onchain-liquidity_sample_20pct.pdf)
- **[Order Flow, Footprint Charts & Auction Market Theory](https://rsmonographs.com/monographs/order-flow-footprint-auction-market-theory?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=secondary-monograph)** — 996 pp. · 254+ worked problems · [Free 20% Sample PDF](https://pub-a3680ffc9dfd476eb20651b1e4551ddb.r2.dev/samples/order-flow-footprint-auction-market-theory_sample_20pct.pdf)
- **[Quantitative Pairs Trading, Cointegration & Market-Neutral StatArb](https://rsmonographs.com/monographs/quantitative-pairs-trading-cointegration-statarb?utm_source=github&utm_medium=systematic-trading-backtest-validation-python&utm_campaign=track-06&utm_content=secondary-monograph)** — 983 pp. · 180+ worked problems · [Free 20% Sample PDF](https://pub-a3680ffc9dfd476eb20651b1e4551ddb.r2.dev/samples/quantitative-pairs-trading-cointegration-statarb_sample_20pct.pdf)

---

## Explore the Rest of the RS Monographs GitHub Network

- **Central Index, All 58 Volumes & Official Errata:** [`rs-monographs/quantitative-monographs-labs`](https://github.com/rs-monographs/quantitative-monographs-labs)
- [`rs-monographs/prop-firm-drawdown-kelly-python`](https://github.com/rs-monographs/prop-firm-drawdown-kelly-python) — Prop Firm Drawdown Mathematics & Optimal Position Sizing
- [`rs-monographs/0dte-options-gex-python`](https://github.com/rs-monographs/0dte-options-gex-python) — 0DTE Options, Dealer Gamma Exposure (GEX) & Pin Risk
- [`rs-monographs/stochastic-derivatives-black-scholes-frm-python`](https://github.com/rs-monographs/stochastic-derivatives-black-scholes-frm-python) — Stochastic Derivatives, FRM Risk & CFA Quantitative Core

---

## Errata, Bug Reports & Academic Citation

- **Found a typo, edge case, or numerical discrepancy?** Report it in the [Official RS Monographs Errata Tracker](https://github.com/rs-monographs/quantitative-monographs-labs/issues/new?template=errata.yml).
- **Citation:** Click **"Cite this repository"** in the GitHub sidebar (powered by [`CITATION.cff`](CITATION.cff)) or use BibTeX:

```bibtex
@software{rsmonographs_systematic_trading_backtest_validation_python,
  author = {RS Monographs Editorial Desk},
  title  = {Systematic Trading Validation, Order Flow & Crypto Perpetuals — Verified Python Companion Laboratories},
  year   = {2026},
  url    = {https://github.com/rs-monographs/systematic-trading-backtest-validation-python},
  note   = {Companion code for Systematic Trading & Quantitative Backtest Validation (https://rsmonographs.com/tracks/systematic-trading-validation-perps)}
}
```

## License

All Python scripts and Jupyter notebooks in this repository are released under the **MIT License** (see [`LICENSE`](LICENSE)). Linked full-text monographs, sample PDFs, and editorial diagrams remain **Copyright © 2026 RS Monographs — All Rights Reserved**.
