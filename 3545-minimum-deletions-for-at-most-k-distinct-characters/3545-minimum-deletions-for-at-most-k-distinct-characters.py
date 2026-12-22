from collections import Counter


class Solution:

  def minDeletion(self, s: str, k: int) -> int:
    # Count the frequency of each character
    freqs = list(Counter(s).values())

    # If distinct characters are already <= k, return 0
    if len(freqs) <= k:
      return 0

    # Sort frequencies in ascending order
    freqs.sort()

    # Delete the (distinct_count - k) characters with the lowest frequencies
    deletions_needed = len(freqs) - k
    return sum(freqs[:deletions_needed])
