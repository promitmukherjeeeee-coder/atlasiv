// C# reference of the Phase 0 FX0-ALLOC allocation contract (priority classes, then largest-remainder proportional,
// stable-id tie-break). Integer arithmetic only. Cross-checks tools/phase0_validate.py. Not engine code.
using System.Numerics;
record Req(string Id, int Priority, long Demand);
static class Alloc {
    public static SortedDictionary<string, long> Ration(long available, IReadOnlyList<Req> reqs) {
        var outp = new SortedDictionary<string, long>(StringComparer.Ordinal); long left = available;
        foreach (var prio in reqs.Select(r => r.Priority).Distinct().OrderBy(p => p)) {
            var cls = reqs.Where(r => r.Priority == prio).ToList(); long tot = cls.Sum(r => r.Demand);
            if (tot <= left) { foreach (var r in cls) outp[r.Id] = r.Demand; left -= tot; continue; }
            var baseAlloc = cls.ToDictionary(r => r.Id, r => (long)(new BigInteger(left) * r.Demand / tot));
            long rest = left - baseAlloc.Values.Sum();
            foreach (var r in cls.OrderByDescending(r => (long)(new BigInteger(left) * r.Demand % tot)).ThenBy(r => r.Id, StringComparer.Ordinal).Take((int)rest)) baseAlloc[r.Id] += 1;
            foreach (var kv in baseAlloc) outp[kv.Key] = kv.Value; left = 0;
        }
        return outp;
    }
}
static class Program {
    static int Main() {
        var cases = new (string Key, long Avail, long[] Demands, long[] Expected)[] {
            ("steel_t", 100, new long[]{60, 45, 35}, new long[]{60, 23, 17}),
            ("labour_ph", 12000, new long[]{6000, 5000, 4000}, new long[]{6000, 3333, 2667}),
            ("network_MW", 50, new long[]{30, 20, 15}, new long[]{30, 11, 9}) };
        int fails = 0;
        foreach (var c in cases) {
            var reqs = new List<Req>{ new("RQ-1", 1, c.Demands[0]), new("RQ-2", 2, c.Demands[1]), new("RQ-3", 2, c.Demands[2]) };
            var got = Alloc.Ration(c.Avail, reqs); var arr = got.Values.ToArray();
            bool ok = arr.SequenceEqual(c.Expected) && arr.Sum() <= c.Avail;
            Console.WriteLine($"{(ok ? "PASS" : "FAIL")} FX0-ALLOC {c.Key}: [{string.Join(", ", arr)}]"); if (!ok) fails++;
        }
        return fails == 0 ? 0 : 1;
    }
}
