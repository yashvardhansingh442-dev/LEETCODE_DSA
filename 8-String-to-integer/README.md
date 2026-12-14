# 8. String to Integer (atoi)

**Difficulty:** Medium  
**Link:** https://leetcode.com/problems/string-to-integer-atoi/  
**Pattern:** String parsing / simulation (single pass, state machine style)

## Problem Understanding

Implement `myAtoi(s)` that converts a string to a 32-bit signed integer, following these rules in order:

1. **Whitespace:** skip leading spaces `' '`.
2. **Sign:** if the next character is `'-'` or `'+'`, record the sign; otherwise assume positive.
3. **Digits:** read digits until a non-digit or the end of the string. Leading zeros don't matter. If no digits were read, the result is `0`.
4. **Clamp:** if the value is outside `[-2^31, 2^31 - 1]`, round it to the nearest bound.

You may not use built-in string-to-number conversion (`int()`, `atoi`, `parseInt`, etc.), so the number must be built manually.

**Constraints:** `0 <= s.length <= 200`; `s` contains letters, digits, `' '`, `'+'`, `'-'`, `'.'`.

## Approach

Walk through the string once with a single index `i`, handling the four phases in order: whitespace, sign, digits, clamp.

Build the number digit by digit using `result = result * 10 + digit`. The key trick is to **check for overflow before appending the next digit**, so the value never exceeds the 32-bit range (which matters in languages with fixed-width ints, and keeps the logic language-independent).

Overflow check, with `INT_MAX = 2147483647`:

- `INT_MAX // 10 = 214748364`, and the last digit of `INT_MAX` is `7`.
- If `result > 214748364`, adding any digit overflows.
- If `result == 214748364` and `digit > 7`, it overflows.
- For negatives, the lower bound is `-2147483648`, so a digit of `8` would still fit, but clamping to `INT_MIN` in that case gives the same answer, so one shared check is enough.

## Algorithm

1. Set `i = 0`, `n = len(s)`, `sign = 1`, `result = 0`.
2. Advance `i` while `s[i] == ' '`.
3. If `s[i]` is `'+'` or `'-'`, set `sign` accordingly and advance `i`.
4. While `s[i]` is a digit:
   - Convert it: `digit = ord(s[i]) - ord('0')`.
   - If appending it would overflow, return `INT_MAX` (positive) or `INT_MIN` (negative).
   - Otherwise `result = result * 10 + digit`, advance `i`.
5. Return `sign * result`.

## Code

```python
class Solution:
    def myAtoi(self, s: str) -> int:
        INT_MAX = 2**31 - 1
        INT_MIN = -2**31

        i, n = 0, len(s)

        # 1. skip leading whitespace
        while i < n and s[i] == ' ':
            i += 1

        # 2. read optional sign
        sign = 1
        if i < n and s[i] in '+-':
            if s[i] == '-':
                sign = -1
            i += 1

        # 3. read digits, clamping on overflow
        result = 0
        while i < n and '0' <= s[i] <= '9':
            digit = ord(s[i]) - ord('0')

            if result > INT_MAX // 10 or (result == INT_MAX // 10 and digit > 7):
                return INT_MAX if sign == 1 else INT_MIN

            result = result * 10 + digit
            i += 1

        return sign * result
```

## Line-by-Line Explanation

- `INT_MAX = 2**31 - 1` / `INT_MIN = -2**31`: the 32-bit signed bounds used for clamping.
- `i, n = 0, len(s)`: `i` is the read pointer, `n` the string length (cached).
- `while i < n and s[i] == ' ': i += 1`: skips leading whitespace; the `i < n` guard avoids indexing past the end.
- `sign = 1`: default is positive.
- `if i < n and s[i] in '+-':`: checks for an optional sign, again guarded by `i < n`.
- `if s[i] == '-': sign = -1`: records a negative sign; `'+'` keeps `sign = 1`.
- `i += 1` (after the sign): moves past the sign character. Only one sign is consumed, so `"+-12"` yields `0`.
- `result = 0`: accumulator for the number.
- `while i < n and '0' <= s[i] <= '9':`: keeps reading while the current char is a digit; stops at the first non-digit.
- `digit = ord(s[i]) - ord('0')`: manual char-to-digit conversion (no `int()`).
- `if result > INT_MAX // 10 or (...)`: detects that `result * 10 + digit` would exceed `INT_MAX`.
- `return INT_MAX if sign == 1 else INT_MIN`: clamps to the right bound by sign.
- `result = result * 10 + digit`: appends the digit.
- `return sign * result`: applies the sign. If no digits were read, `result` is still `0`, so this returns `0`.

## Dry Run

Input: `s = "   -042"`

| Phase | i | char | Action | sign | result |
|-------|---|------|--------|------|--------|
| Whitespace | 0 | `' '` | skip | 1 | 0 |
| Whitespace | 1 | `' '` | skip | 1 | 0 |
| Whitespace | 2 | `' '` | skip | 1 | 0 |
| Sign | 3 | `'-'` | negative, `i -> 4` | -1 | 0 |
| Digits | 4 | `'0'` | `0*10+0` | -1 | 0 |
| Digits | 5 | `'4'` | `0*10+4` | -1 | 4 |
| Digits | 6 | `'2'` | `4*10+2` | -1 | 42 |
| End | 7 | n/a | `i == n`, stop | -1 | 42 |

Return `-1 * 42 = -42`.

Overflow example: `s = "91283472332"`. After reading `912834723`, `result = 912834723 > 214748364`, so the next digit triggers the check and the function returns `2147483647`.

## Complexity

- **Time:** `O(n)`. Each character is visited at most once.
- **Space:** `O(1)`. Only a few integer variables are used.

## Edge Cases

| Input | Output | Why |
|-------|--------|-----|
| `""` | `0` | Nothing to read; `result` stays `0`. |
| `"   "` | `0` | Only whitespace; `i` reaches `n`. |
| `"+"` / `"-"` | `0` | Sign with no digits. |
| `"+-12"` | `0` | Only one sign is allowed; `'-'` is a non-digit, so reading stops. |
| `"0-1"` | `0` | Stops at the `'-'` after reading `0`. |
| `"words and 987"` | `0` | First non-space char is not a sign or digit. |
| `"1337c0d3"` | `1337` | Stops at the first non-digit `'c'`. |
| `"3.14"` | `3` | `'.'` is a non-digit, so reading stops. |
| `"  +0 123"` | `0` | Stops at the space after `0`. |
| `"2147483647"` | `2147483647` | Exactly `INT_MAX`, no clamping. |
| `"2147483648"` | `2147483647` | One above max, so clamp to `INT_MAX`. |
| `"-2147483648"` | `-2147483648` | Exactly `INT_MIN`, fits. |
| `"-91283472332"` | `-2147483648` | Far below min, so clamp to `INT_MIN`. |

## Key Takeaways

- Order matters: **whitespace -> sign -> digits -> clamp**.
- Check overflow *before* multiplying, not after.
- Always guard index access with `i < n`.
- Only one sign character is allowed, and `'.'` is not part of the integer.
