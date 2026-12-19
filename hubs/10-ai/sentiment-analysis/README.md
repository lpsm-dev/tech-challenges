# Polarity decisions

The historical project cleaned short messages, passed them to TextBlob and stored labels. This exercise isolates the cleanup and label boundary using synthetic messages and preassigned scores. There is no model download and no social network access.

Run inside this directory with Python 3.

```sh
python3 sentiment.py
python3 -m doctest sentiment.py
```

| Cleaned text | Supplied score | Expected code |
| --- | ---: | ---: |
| this helps | 0.8 | 1 |
| The report arrived | 0 | 0 |
| Another delay | -0.5 | -1 |

## Experiment

Change the middle score to 0.01. Why did the label flip? The original rule treats only exact zero as neutral. Try a neutral interval around zero and add boundary cases to the examples. Compare the count of neutral labels before and after the change. The supplied examples test the decision rule. Measuring model quality would require independent human labels.

Adapted from `twitter-sentimental-analysis-covid` at `8aff125`, especially `code/analyzer/sentiment.py` and `code/preprocessing/tweet.py`. See [LICENSE](LICENSE).
