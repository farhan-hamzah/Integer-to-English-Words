class Solution:
    def numberToWords(self, num: int) -> str:
        if num == 0:
            return "Zero"

        below_20 = [
            "", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine",
            "Ten", "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen",
            "Sixteen", "Seventeen", "Eighteen", "Nineteen"
        ]
        tens = ["", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"]

        def two_digit(n: int) -> str:
            if n < 20:
                return below_20[n]
            return tens[n // 10] + ("" if n % 10 == 0 else " " + below_20[n % 10])

        def three_digit(n: int) -> str:
            if n < 100:
                return two_digit(n)
            return (
                below_20[n // 100] + " Hundred"
                + ("" if n % 100 == 0 else " " + two_digit(n % 100))
            )

        parts = []
        for label, value in (("Billion", 10**9), ("Million", 10**6), ("Thousand", 10**3), ("", 1)):
            if num >= value:
                chunk = num // value
                num %= value
                words = three_digit(chunk)
                parts.append(words + ("" if label == "" else " " + label))

        return " ".join(parts)
