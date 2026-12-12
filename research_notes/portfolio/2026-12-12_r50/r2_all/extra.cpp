// Additional strict samples are used only after the unique product-root case.
#include "kernel.hpp"
int main() {
    init_states();
    linear_bank();
    State same = full ^ tests[26] ^ tests[20];
    const Mask added = bit(125) | bit(126);
    assert((same.p&added)==added && (same.m&added)==added);
    State old{same.p&~added, same.m&~added};
    bool before = linear(old,5), after = linear(same,5);
    assert(before && !after);
    cout << "{\"linear_partitions\":" << tests.size()
         << ",\"old_possible\":" << int(before) << ",\"new_possible\":" << int(after)
         << ",\"forced_walls\":" << wall_count(same)
         << ",\"forced_outputs\":" << outputs(same) << "}\n";
}
