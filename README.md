# Advent of Code

My [Advent of Code](https://adventofcode.com/) solutions, organized by year and puzzle day.

| Year | Format | Days |
| --- | --- | --- |
| [2023](2023/) | Jupyter notebooks | [1](2023/1.ipynb) · [2](2023/2.ipynb) · [4](2023/4.ipynb) · [5](2023/5.ipynb) · [6](2023/6.ipynb) · [7](2023/7.ipynb) · [8](2023/8.ipynb) · [9](2023/9.ipynb) |
| [2024](2024/) | Python scripts | [1](2024/1.py) · [2](2024/2.py) · [3](2024/3.py) · [4](2024/4.py) · [5](2024/5.py) · [6](2024/6.py) · [7](2024/7.py) · [9](2024/9.py) · [11](2024/11.py) · [12](2024/12.py) · [13](2024/13.py) · [14](2024/14.py) · [18](2024/18.py) · [19](2024/19.py) · [22](2024/22.py) · [23](2024/23.py) · [25](2024/25.py) |
| [2025](2025/) | Python scripts | [1](2025/1.py) · [2](2025/2.py) · [3](2025/3.py) · [4](2025/4.py) · [5](2025/5.py) · [11](2025/11.py) |

## Running a solution

Start in the year directory so relative input paths resolve. For example, the 2024 day 1 script runs both parts against the example and puzzle inputs.

```sh
cd 2024
python3 1.py
```

For 2023, open the notebook in Jupyter and run the cells in order.

```sh
cd 2023
jupyter lab 1.ipynb
```

## Inputs and dependencies

- **2023** includes puzzle inputs in [data/](2023/data/). Day 5 uses `tqdm`. Day 7 expects a sample named `demo7.txt` beside the notebook. To use the bundled puzzle input, change both `demo7.txt` references to `data/7.txt`.
- **2024** includes puzzle and example inputs for days 1–6 in [data/](2024/data/). For later days, supply the filenames referenced in the script. Day 23 uses `networkx`.
- **2025** requires local inputs. Create `2025/data/` and add the files named by the script, including any `demo` files it reads. Day 11 uses `networkx`.
