class Solution:
    def myAtoi(self, s: str) -> int:
        INT_MAX, INT_MIN = 2**31 - 1, -2**31
        i, n = 0, len(s)

        # 1. Skip leading whitespace
        while i < n and s[i] == ' ':
            i += 1

        # 2. Read optional sign
        sign = 1
        if i < n and s[i] in '+-':
            if s[i] == '-':
                sign = -1
            i += 1

        # 3. Read digits, stop at first non-digit
        result = 0
        while i < n and s[i].isdigit():
            result = result * 10 + int(s[i])

            # 4. Clamp to 32-bit range
            if sign * result >= INT_MAX:
                return INT_MAX
            if sign * result <= INT_MIN:
                return INT_MIN
            i += 1

        return sign * result
