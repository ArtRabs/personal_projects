# Personal Projects

A collection of quick utility scripts to automate file operations.

## Scripts

### `leetcode_title_to_python_file_name.py`

Converts a LeetCode problem title into a valid Python file name.

**Features:**
- Replaces spaces with underscores
- Converts to lowercase
- Removes `.` after the first numbers
- Generate comments relating to title
- Generate commit message relating to title
- Automatically appends `.py` extension

**Usage:**

```bash
python leetcode_title_to_python_file_name.py
```

Then enter the LeetCode problem title when prompted:

```
Convert: Two Sum
```

Output:
```
two_sum.py
```

---

**With Comment and Commit Message**  

```
Convert: 334. Increasing Triplet Subsequence
```

Optional: Press enter to add comment, otherwise type something then enter
```
Add comment? 
```

```
Add commit message?
```

Output:

```
# LeetCode 334 Increasing Triplet Subsequence 
# URL: https://leetcode.com/problems/increasing-triplet-subsequence/ 
# Difficulty: Easy / Medium / Hard 
# Language: Python 3.10+ 

feat: Add solution for LeetCode: 334 Increasing Triplet Subsequence and update README

334_increasing_triplet_subsequence.py
```

---

This is a hobby project for personal productivity.
