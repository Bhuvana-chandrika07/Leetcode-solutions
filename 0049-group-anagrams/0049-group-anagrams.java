class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {
        Map<String, List<String>> map = new HashMap<>();

        for (String s : strs) {
            map.computeIfAbsent(getKey(s), k -> new ArrayList<>()).add(s);
        }

        return new ArrayList<>(map.values());
    }

    private String getKey(String word) {

        char[] chars = word.toCharArray();

        Arrays.sort(chars);

        return new String(chars);
    }
}