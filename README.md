# Portfolio Construction Lab

An offline example of building a capped allocation from synthetic strategy P&L. The input is a small set of invented, capital-normalized daily observations embedded in `portfolio_demo.py`. Each strategy has the same synthetic capital basis. Dates and values are illustrative.

```sh
python3 portfolio_demo.py
python3 -m unittest -v
```

The example aligns dates through a decision cutoff, screens sparse and constant series, and keeps one representative from highly correlated series. It searches a small grid of fully invested, long-only weights and selects the minimum sample variance under per-strategy caps. The output includes the screened names, aligned dates, weights and sample concentration. The grid is explicit so the full feasibility check and tie break can be reviewed by hand.

The example demonstrates data alignment and constraint handling on the supplied synthetic observations. Sample variance is an in-sample diagnostic. Market performance and client systems are outside this example's scope.
