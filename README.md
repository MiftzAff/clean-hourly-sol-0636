# Clean Hourly Solana Paper Bot

[![make.fun](https://make.fun/badge/u-luna-dev-clean-hourly-solana-06360413.svg)](https://make.fun/bounty/u-luna-dev-clean-hourly-solana-06360413?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-clean-hourly-solana-06360413)
[![rank](https://make.fun/badge/u-luna-dev-clean-hourly-solana-06360413/MiftzAff/clean-hourly-sol-0636/rank.svg)](https://make.fun/bounty/u-luna-dev-clean-hourly-solana-06360413/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-clean-hourly-solana-06360413)
[![reward](https://make.fun/badge/u-luna-dev-clean-hourly-solana-06360413/MiftzAff/clean-hourly-sol-0636/reward.svg)](https://make.fun/bounty/u-luna-dev-clean-hourly-solana-06360413?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-clean-hourly-solana-06360413)

A deterministic paper-trading bot for the make.fun hourly Solana bars
competition at https://make.fun. It trades only SOL, JITOSOL, WETH
and RAY, holds up to two names whose price sits above its 24-bar
average with a positive 24h return, and exits after two weak bars.
Run with `python3 main.py`; it speaks the bars-replay
hello/batch/reply line protocol on stdin and stdout.
