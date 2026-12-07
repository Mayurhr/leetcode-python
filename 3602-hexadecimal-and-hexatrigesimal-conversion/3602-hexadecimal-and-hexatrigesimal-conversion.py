import numpy as np
class Solution:
    def concatHex36(self, n: int) -> str:
        return hex(n**2)[2:].upper() + np.base_repr(n**3, 36)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna