# LeetCode Solutions Portfolio

A beginner-friendly collection of Python solutions, local test cases, and concise complexity notes for the Activity 7 LeetCode practice assignment. Each solution includes a LeetCode-compatible `Solution` class and a small local test runner that prints expected and actual results.

> **Student:** `[Your Name]`  
> **Roll number:** `[Your Roll Number]`  
> **LeetCode profile:** [Add your profile URL](https://leetcode.com/)  
> **GitHub profile:** [Add your profile URL](https://github.com/)

## Project objectives

- Practice common data structures and algorithms using Python.
- Keep each problem's code, tests, and explanation together.
- Record progress honestly; local tests do not mean a LeetCode submission was accepted.
- Use this repository as a learning portfolio and update it after making real submissions.

## Technologies

- Python 3
- Markdown
- HTML, CSS, and vanilla JavaScript (optional dashboard)
- Git and GitHub

## Repository structure

```text
leetcode-solutions/
├── README.md
├── PROGRESS.md
├── dashboard/
│   ├── index.html
│   ├── styles.css
│   └── script.js
├── arrays-strings/
│   ├── two_sum.py
│   ├── two_sum.md
│   ├── reverse_string.py
│   ├── reverse_string.md
│   ├── valid_anagram.py
│   ├── valid_anagram.md
│   ├── best_time_to_buy_and_sell_stock.py
│   ├── best_time_to_buy_and_sell_stock.md
│   ├── longest_common_prefix.py
│   └── longest_common_prefix.md
├── basic-algorithms/
│   ├── binary_search.py
│   ├── binary_search.md
│   ├── move_zeroes.py
│   └── move_zeroes.md
├── stacks/
│   ├── valid_parentheses.py
│   └── valid_parentheses.md
└── linked-lists/
    ├── reverse_linked_list.py
    └── reverse_linked_list.md
```

## Table of contents

- [Arrays & Strings](arrays-strings/)
- [Basic Algorithms](basic-algorithms/)
- [Stacks](stacks/)
- [Linked Lists (bonus)](linked-lists/)
- [Progress tracker](PROGRESS.md)
- [Portfolio dashboard](dashboard/index.html)

## Completed locally

“Implemented locally” means the solution and its included local tests are present in this repository. It does **not** mean the solution has been submitted to or accepted by LeetCode.

| Problem | Topic | Difficulty | Solution and notes |
|---|---|---|---|
| Two Sum | Arrays & Strings | Easy | [Python](arrays-strings/two_sum.py) · [Notes](arrays-strings/two_sum.md) |
| Reverse String | Arrays & Strings | Easy | [Python](arrays-strings/reverse_string.py) · [Notes](arrays-strings/reverse_string.md) |
| Valid Anagram | Arrays & Strings | Easy | [Python](arrays-strings/valid_anagram.py) · [Notes](arrays-strings/valid_anagram.md) |
| Best Time to Buy and Sell Stock | Arrays & Strings | Easy | [Python](arrays-strings/best_time_to_buy_and_sell_stock.py) · [Notes](arrays-strings/best_time_to_buy_and_sell_stock.md) |
| Longest Common Prefix | Arrays & Strings | Easy | [Python](arrays-strings/longest_common_prefix.py) · [Notes](arrays-strings/longest_common_prefix.md) |
| Binary Search | Basic Algorithms | Easy | [Python](basic-algorithms/binary_search.py) · [Notes](basic-algorithms/binary_search.md) |
| Move Zeroes | Basic Algorithms | Easy | [Python](basic-algorithms/move_zeroes.py) · [Notes](basic-algorithms/move_zeroes.md) |
| Valid Parentheses | Stacks | Easy | [Python](stacks/valid_parentheses.py) · [Notes](stacks/valid_parentheses.md) |
| Reverse Linked List (bonus) | Linked Lists | Easy | [Python](linked-lists/reverse_linked_list.py) · [Notes](linked-lists/reverse_linked_list.md) |

## Run and test in VS Code

1. Open this folder in VS Code.
2. Select a Python 3 interpreter using **Python: Select Interpreter** from the Command Palette.
3. Open a problem's `.py` file and select **Run Python File in Terminal**, or run it from the integrated terminal. For example:

   ```bash
   python3 arrays-strings/two_sum.py
   ```

4. Each file runs at least two local test cases and prints the expected result, actual result, and pass/fail status. Run every solution's examples from the project root with:

   ```bash
   for file in arrays-strings/*.py basic-algorithms/*.py stacks/*.py linked-lists/*.py; do
     python3 "$file" || exit 1
   done
   ```

   Each script exits with an error if one of its examples fails.
5. To submit to LeetCode, copy only the relevant `Solution` class and any required method into the problem's editor. The local test code is protected by `if __name__ == "__main__":` and is not needed for submission.

Open `dashboard/index.html` in a browser to view the responsive portfolio dashboard. Edit the profile and repository links in `dashboard/script.js` when those URLs are available.

## GitHub setup and submission

From the project root, replace the example remote with your own repository URL:

```bash
git init
git add .
git commit -m "Add LeetCode practice portfolio"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
git push -u origin main
```

If `origin` is already configured, update it instead of adding it again:

```bash
git remote set-url origin https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
git push -u origin main
```

After you submit a problem on LeetCode, update `PROGRESS.md` with the real submission date, time spent, and status. Never mark a problem accepted until LeetCode confirms it.
