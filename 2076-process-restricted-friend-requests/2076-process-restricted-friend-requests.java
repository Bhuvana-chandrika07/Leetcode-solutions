class Solution {

    private int[] parent;
    private int[] rank;

    public boolean[] friendRequests(
        int n,
        int[][] restrictions,
        int[][] requests
    ) {

        parent = new int[n];
        rank = new int[n];

        // Initialize DSU
        for (int i = 0; i < n; i++) {
            parent[i] = i;
        }

        boolean[] result = new boolean[requests.length];

        for (int i = 0; i < requests.length; i++) {

            int u = requests[i][0];
            int v = requests[i][1];

            int rootU = find(u);
            int rootV = find(v);

            boolean canBeFriends = true;

            // Check every restriction
            for (int[] restriction : restrictions) {

                int rootX = find(restriction[0]);
                int rootY = find(restriction[1]);

                // Check whether this merge violates a restriction
                if ((rootU == rootX && rootV == rootY) ||
                    (rootU == rootY && rootV == rootX)) {

                    canBeFriends = false;
                    break;
                }
            }

            result[i] = canBeFriends;

            // Merge only if the request is valid
            if (canBeFriends) {
                union(rootU, rootV);
            }
        }

        return result;
    }

    // Path Compression
    private int find(int x) {

        if (parent[x] != x) {
            parent[x] = find(parent[x]);
        }

        return parent[x];
    }

    // Union by Rank
    private void union(int x, int y) {

        if (x == y) {
            return;
        }

        if (rank[x] < rank[y]) {
            parent[x] = y;
        } 
        else if (rank[x] > rank[y]) {
            parent[y] = x;
        } 
        else {
            parent[y] = x;
            rank[x]++;
        }
    }
}