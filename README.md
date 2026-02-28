# Personal Projects

A collection of quick utility scripts to automate file operations.

## Scripts

### `leetcode_title_to_python_file_name.py`

Converts a LeetCode problem title into a valid Python file name.

**Features:**
- Replaces spaces with underscores
- Converts to lowercase
- Removes `.` after the first numbers
- Automatically appends `.py` extension

**Usage:**

```bash
python leetcode_title_to_python_file_name.py
```

Then enter the LeetCode problem title when prompted:

```
Two Sum
```

Output:
```
two_sum.py
```

**Example:**
- Input: `Longest Substring Without Repeating Characters`  
    → Output: `longest_substring_without_repeating_characters.py`
- Input: `334. Increasing Triplet Subsequence`  
    → Output: `334_increasing_triplet_subsequence.py`

---

This is a hobby project for personal productivity.
