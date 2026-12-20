from typing import List


class Solution:

  def maxProfit(self, prices: List[int]) -> int:
    if not prices:
      return 0

    # Base cases before day 0
    hold = -prices[0]  # Buying on day 0
    sold = 0  # Impossible to sell on day 0, safe baseline
    rest = 0  # Doing nothing on day 0

    for price in prices[1:]:
      prev_sold = sold

      # Update states simultaneously
      sold = hold + price
      hold = max(hold, rest - price)
      rest = max(rest, prev_sold)

    # Maximum profit occurs when we don't end the last day holding stock
    return max(sold, rest)
