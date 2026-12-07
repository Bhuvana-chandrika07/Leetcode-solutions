class Solution {
public:
    bool is_seq(string &w1, string &w2) {
        int m = w1.size();
        int n = w2.size();

        if (n - m != 1) {
            return false;
        }

        int i = 0;
        int j = 0;

        while (i < m && j < n) {
            if (w1[i] == w2[j]) {
                i++;
            }
            j++;
        }

        return i == m;
    }

    static bool compare(const string &s1, const string &s2) {
        return s1.size() < s2.size();
    }

    int longestStrChain(vector<string>& words) {
        int n = words.size();

        sort(words.begin(), words.end(), compare);

        vector<int> dp(n + 1, 1);

        for (int i = 0; i < n; i++) {
            for (int j = 0; j < i; j++) {
                if (is_seq(words[j], words[i])) {
                    dp[i] = max(dp[i], dp[j] + 1);
                }
            }
        }

        return *max_element(dp.begin(), dp.end());
    }
};