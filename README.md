[![make.fun](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/piratedyan-02/makefun-best-python-oneliner/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/piratedyan-02/makefun-best-python-oneliner/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

# Best One Line of Python

Entry for the make.fun bounty **"Best One Line of Python"**
($$2, https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875),
by @piratedyan-02.

One line of Python that does something surprising and genuinely useful: FizzBuzz for 1–100 in a single expression. It runs as written — string multiplication builds 'Fizz'/'Buzz', `or str(i)` falls back to the number — and it is tight at 82 characters with no wasted token.

The line (81 characters, limit 1000):

> print('\n'.join('Fizz'*(i%3==0)+'Buzz'*(i%5==0) or str(i) for i in range(1,101)))

## Run

```sh
python3 main.py
# writes /output/entry.txt
```
