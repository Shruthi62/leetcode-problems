class Solution:
    def convertToBase7(self, num: int) -> str:
        if num == 0:
            return "0"

        sign = ""
        if num < 0:
            sign = "-"
            num = abs(num)

        result = []

        while num > 0:
            remainder = num % 7
            result.append(str(remainder))
            num = num // 7

        return sign + "".join(result[::-1])