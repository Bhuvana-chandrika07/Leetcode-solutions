#define all(x) x.begin(), x.end()

class DisjointSet {
public:
    vector<int> par;

    DisjointSet(int n) {
        par.resize(n);
        for (int i = 0; i < n; i++) {
            par[i] = i;
        }
    }

    int find(int x) {
        if (par[x] == x) {
            return x;
        }
        return par[x] = find(par[x]);
    }

    void unite(int a, int b) {
        a = find(a);
        b = find(b);
        if (a != b) {
            par[b] = a;
        }
    }
};

class Solution {
public:
    string smallestStringWithSwaps(string s, vector<vector<int>>& pairs) {
        int n = s.size();
        DisjointSet dsu(n);

        // Step 1: Connect swap pairs into components
        for (const auto& p : pairs) {
            dsu.unite(p[0], p[1]);
        }

        // Step 2: Group indices belonging to the same component root
        unordered_map<int, vector<int>> grp;
        for (int i = 0; i < n; i++) {
            grp[dsu.find(i)].push_back(i);
        }

        // Step 3: Extract, sort, and reassign characters for each component
        for (auto& [root, indices] : grp) {
            string letters;
            letters.reserve(indices.size());
            for (int idx : indices) {
                letters += s[idx];
            }

            sort(all(letters));

            for (size_t j = 0; j < indices.size(); j++) {
                s[indices[j]] = letters[j];
            }
        }

        return s;
    }
};