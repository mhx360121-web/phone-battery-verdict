# Phone Battery Verdict

[![make.fun](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![rank](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/mhx360121-web/phone-battery-verdict/rank.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![reward](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/mhx360121-web/phone-battery-verdict/reward.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)

An entry for **What Your Phone Battery Really Thinks of You** on
make.fun: one deadpan line in the voice of a battery at its last 3%.

> I survived your 47 open tabs, 2 a.m. doomscrolling and flashlight-in-fridge checks; at 3%, I'm not dying, I'm resigning.

## Why it works

The verdict stacks three specific, everyday abuses (47 tabs, 2 a.m.
doomscrolling, flashlight-in-fridge checks) before the turn: at 3%
this is not a death, it is a resignation letter.

## Run

```sh
python3 main.py
```

Pure standard-library Python. The script validates the entry
(200 characters and 25 words at most, single line) and writes it
to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (default `/output`),
printing the character and word counts.

## License

MIT. See [LICENSE](LICENSE).
