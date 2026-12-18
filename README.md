# Portfolio Construction Lab

An offline example of building a capped allocation from synthetic strategy P&L. The input is a small set of invented, capital-normalized daily observations embedded in `portfolio_demo.py`. Each strategy has the same synthetic capital basis. Dates and values are illustrative.

```sh
python3 portfolio_demo.py
python3 -m unittest -v
```

The example aligns dates through a decision cutoff and screens sparse and constant series. It considers names in alphabetical order and drops a candidate when its Pearson correlation with a retained series is at least 0.95. The earlier name stays as the representative. Negatively correlated series remain eligible as potential hedges.

It searches a grid of fully invested, long-only weights from 20% to 60% per strategy in 10-point increments. The lowest sample variance wins, with ties resolved by the first weight tuple in name order. The output lists the screened names, aligned dates, weights and weight concentration.

The fixture has six synthetic dates. The same aligned observations determine both the weights and the reported sample variance. This example covers alignment and constraint handling. Market performance and client systems are outside its scope.

No license has been specified for this repository.
