// Sorts the hits of search.cpp into really different diagrams.
//   g++ -std=c++20 -O3 -o classes classes.cpp
//   ./classes hits.txt       (a few seconds; on Windows .\classes hits.txt)
// It counts in two ways. Both ignore the outer region, and left or right.
//   1. All curves have the same colour: only the points and arcs of the drawing count.
//   2. Every curve has its own colour, but it doesn't matter which one. Then it also counts how the
//      curves go on at each point.
// Prints one line of 42 numbers for each diagram of the first kind, in the format of diagrams.txt
// (the choice and the order of the lines can differ from that file).
#include <algorithm>
#include <cstring>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <sstream>
#include <string>
using namespace std;

int after_[128][128], before_[128][128];   // after_[x][y] = z: around a point come regions x, y, z

int turn(int x, int k) { return ((x << k) | (x >> (7 - k))) & 127; }

// Number the regions in the order in which a walk from the step (x, y) meets them, and write down
// the neighbours of every region in cyclic order. With `colours`, also write down the curve between
// them; the curves get the names 0, 1, 2, ... in the order in which they appear.
string code_from(int x, int y, bool mirror, bool colours) {
    int number[128], region[128], first[128], head = 0, tail = 0, name[128], names = 0;
    memset(number, -1, sizeof number);
    memset(name, -1, sizeof name);
    string code;
    number[x] = 0; region[0] = x; first[0] = y; tail = 1;
    while (head < tail) {
        int u = region[head], start = first[head], w = start;
        head++;
        do {
            if (number[w] < 0) { number[w] = tail; region[tail] = w; first[tail] = u; tail++; }
            code += char(number[w]);
            if (colours) {
                if (name[u ^ w] < 0) name[u ^ w] = names++;
                code += char(name[u ^ w]);
            }
            w = mirror ? before_[u][w] : after_[w][u];
        } while (w != start);
        code += char(-1);
    }
    return code;
}

int main(int argc, char** argv) {
    if (argc != 2) { cerr << "usage: classes hits.txt\n"; return 1; }
    ifstream in(argv[1]);
    string line;
    map<string, string> found;
    set<string> coloured;
    long hits = 0;
    while (getline(in, line)) {
        istringstream numbers(line);
        int row[3][14];
        for (auto& r : row) for (int& x : r) if (!(numbers >> x)) { cerr << "bad line\n"; return 1; }
        reverse(row[2], row[2] + 14);
        hits++;
        for (auto& r : row) for (int k = 0; k < 7; k++) for (int i = 0; i < 14; i++) {
            int x = turn(r[i], k), y = turn(r[(i + 1) % 14], k), z = turn(r[(i + 2) % 14], k);
            after_[x][y] = z; before_[y][z] = x;
        }
        string best, best_coloured;
        // The sevenfold symmetry makes it enough to start at the three given rows.
        for (auto& r : row) for (int i = 0; i < 14; i++) for (bool mirror : {false, true}) {
            int x = r[i], y = r[(i + 1) % 14];
            if (mirror) swap(x, y);
            string c = code_from(x, y, mirror, false), d = code_from(x, y, mirror, true);
            if (best.empty() || c < best) best = c;
            if (best_coloured.empty() || d < best_coloured) best_coloured = d;
        }
        coloured.insert(best_coloured);
        if (!found.count(best)) {
            ostringstream text;
            for (auto& r : row) for (int x : r) text << x << ' ';
            found[best] = text.str();
        }
    }
    for (auto& f : found) cout << f.second << '\n';
    cerr << hits << " hits\n" << found.size() << " different diagrams if all curves have the same colour\n"
         << coloured.size() << " different diagrams if we can tell the curves apart\n";
}
