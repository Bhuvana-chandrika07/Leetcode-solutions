class RandomizedSet {
    Map<Integer, Integer> map;
    List<Integer> list;
    Random rand;

    public RandomizedSet() {
        map = new HashMap<>();
        list = new ArrayList<>();
        rand = new Random();
    }
    
    public boolean insert(int val) {
        if(map.containsKey(val)) return false;

        int idx = list.size();
        map.put(val, idx);
        list.add(val);
        return true;
    }
    
    public boolean remove(int val) {
        if(!map.containsKey(val)) return false;

        int idx = map.get(val);
        int lastIdx = list.size() - 1;
        int lastVal = list.get(lastIdx);

        list.set(idx, lastVal);
        list.remove(lastIdx);
        map.remove(val);

        if(idx != lastIdx) {
            map.put(lastVal, idx);
        }

        return true;
    }
    
    public int getRandom() {
        int n = rand.nextInt(list.size());
        return list.get(n);
    }
}