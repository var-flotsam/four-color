// Search for short merge-and-chain certificates. A Kempe step costs one line per swap of a
// sufficient family; a configuration's proof costs its extensions, its swaps and the lines that
// justify the reducer.
//
//   merge_chain_search INPUT OUTPUT SECONDS
//
// Nothing here has to be trusted: src/check_merge_chains.py decides, and shares no code with this
// file. The program is run by src/merge_chain_search.py, which also writes INPUT:
//   ring size R; then for each configuration
//   index n merges contracts
//   for each vertex 1..n: degree and neighbours
//   for each merge: lines that justify it, then for each ring position 0..R-1 the least position in its block
//   for each contract: lines that justify it, number of edges, the edges
// OUTPUT gets one line (JSON) for each configuration; src/import_merge_chains.py reads it.
//
// Method. A colouring is a number, 2 bits per ring vertex. For every colouring and split the
// results of all swaps are tabulated (RES). A solution is a set of steps closed under "needs";
// it is improved by taking out a few steps and proving what is missing again, cheapest family
// first, with simulated annealing. All reducers get a quick proof, the best ones more time.
// Steps with 7 pairs of change edges are never used (ring size at least 14 only).
#include <bits/stdc++.h>
using namespace std;
typedef uint64_t u64;
typedef uint32_t u32;
int R, N;
vector<u32> code;
unordered_map<u32, int> idOf;
mt19937 rng;
double now() { return chrono::duration<double>(chrono::steady_clock::now().time_since_epoch()).count(); }
inline double un() { return (rng() >> 5) / 134217728.0; }
const double INF = 1e300;
// renames the colours in order of first appearance
u32 canonise(u32 x) {
  int m[4] = {-1, -1, -1, -1}, k = 0;
  u32 y = 0;
  for (int i = 0; i < R; i++) {
    int c = (x >> (2 * i)) & 3;
    if (m[c] < 0) m[c] = k++;
    y |= (u32)m[c] << (2 * i);
  }
  return y;
}
// all ring colourings in standard form
void gen(int i, u32 x, int used) {
  if (i == R) {
    if (((x >> (2 * (R - 1))) & 3) != (x & 3)) code.push_back(x);
    return;
  }
  int p = (x >> (2 * (i - 1))) & 3;
  for (int c = 0; c < min(used + 1, 4); c++)
    if (c != p) gen(i + 1, x | (u32)c << (2 * i), max(used, c + 1));
}
// Tables for m pairs of change edges, numbered 0..2m-1
struct Tab {
  vector<pair<int, int>> ch;           // chords {x, y}; those with x + y = 2c + 1 (mod 2m) have the numbers cm..cm+m-1
  vector<u64> mat;                     // non-crossing matchings as sets of chords
  vector<array<unsigned char, 8>> fam; // sufficient families of m chords
  vector<vector<int>> D;               // swaps, given by their end edges: the chords, then sets of 4 and 6 edges
  vector<array<u64, 3>> cov;           // for each swap the matchings that allow it
  vector<vector<int>> by;              // for each matching the swaps it allows
  int nel = 0, nmat = 0;               // numbers of swaps and of matchings
} T_[8];
void matchings(const vector<int> &p, vector<vector<pair<int, int>>> &out) {
  if (p.empty()) {
    out.push_back({});
    return;
  }
  for (size_t j = 1; j < p.size(); j += 2) {
    vector<vector<pair<int, int>>> A, B;
    matchings(vector<int>(p.begin() + 1, p.begin() + j), A);
    matchings(vector<int>(p.begin() + j + 1, p.end()), B);
    for (auto &a : A)
      for (auto &b : B) {
        auto c = a;
        c.insert(c.end(), b.begin(), b.end());
        c.push_back({p[0], p[j]});
        out.push_back(c);
      }
  }
}
void mktab() {
  for (int m = 1; m <= 6; m++) {
    Tab &t = T_[m];
    int n = 2 * m;
    map<pair<int, int>, int> ix;
    for (int c = 1; c < n; c += 2)
      for (int x = 0; x < n; x++) {
        int y = ((c - x) % n + n) % n;
        if (x < y) {
          ix[{x, y}] = t.ch.size();
          t.ch.push_back({x, y});
        }
      }
    vector<int> p(n);
    iota(p.begin(), p.end(), 0);
    vector<vector<pair<int, int>>> ms;
    matchings(p, ms);
    for (auto &q : ms) {
      u64 k = 0;
      for (auto &e : q) k |= 1ull << ix[e];
      t.mat.push_back(k);
    }
    // families: one chord per class, enumerated with pruning by the matchings all of whose chords are already refused
    array<unsigned char, 8> f{};
    function<void(int, u64)> go = [&](int c, u64 mask) {
      if (c == m) {
        t.fam.push_back(f);
        return;
      }
      for (int j = 0; j < m; j++) {
        f[c] = c * m + j;
        u64 k = mask | 1ull << f[c];
        u64 dec = ((c + 1) * m >= 64) ? ~0ull : ((1ull << ((c + 1) * m)) - 1);
        bool ok = true;
        for (u64 M : t.mat)
          if (!(M & k) && !(M & ~dec)) {
            ok = false;
            break;
          }
        if (ok) go(c + 1, k);
      }
    };
    go(0, 0);
    t.nmat = ms.size();
    vector<vector<int>> part;
    for (auto &q : ms) {
      vector<int> o(n);
      for (auto &e : q) {
        o[e.first] = e.second;
        o[e.second] = e.first;
      }
      part.push_back(o);
    }
    for (auto &e : t.ch) t.D.push_back({e.first, e.second});
    for (int k = 4; k <= m; k += 2)
      for (int S = 0; S < (1 << n); S++)
        if (__builtin_popcount(S) == k && !(2 * k == n && !(S & 1))) {
          vector<int> d;
          for (int a = 0; a < n; a++)
            if (S >> a & 1) d.push_back(a);
          bool any = false;
          for (auto &o : part) {
            bool ok = true;
            for (int a : d)
              if (!(S >> o[a] & 1)) ok = false;
            any |= ok;
          }
          if (any) t.D.push_back(d);
        }
    t.nel = t.D.size();
    t.by.resize(ms.size());
    for (int e = 0; e < t.nel; e++) {
      int S = 0;
      for (int a : t.D[e]) S |= 1 << a;
      array<u64, 3> c{};
      for (size_t j = 0; j < ms.size(); j++) {
        bool ok = true;
        for (int a : t.D[e])
          if (!(S >> part[j][a] & 1)) ok = false;
        if (ok) {
          c[j >> 6] |= 1ull << (j & 63);
          t.by[j].push_back(e);
        }
      }
      t.cov.push_back(c);
    }
  }
}
// For colouring i and split s: m pairs of change edges; RES[off + e] is the result of swap e
struct Sp {
  int m, off;
};
vector<Sp> SP;
vector<int> RES;
void mkres() {
  SP.resize(3 * (size_t)N);
  for (int i = 0; i < N; i++)
    for (int s = 0; s < 3; s++) {
      u32 x = code[i];
      int cls[16], ch[16], q = 0;
      for (int a = 0; a < R; a++) {
        int c = (x >> (2 * a)) & 3;
        cls[a] = !(c == 0 || c == s + 1);
      }
      for (int a = 0; a < R; a++)
        if (cls[a] != cls[(a + 1) % R]) ch[q++] = a;
      Sp &S = SP[3 * (size_t)i + s];
      S.m = q / 2;
      S.off = RES.size();
      if (S.m < 2 || S.m > 6) {
        S.m = 0;
        continue;
      }
      for (auto &e : T_[S.m].D) {
        u32 y = x;
        for (size_t g = 0; g < e.size(); g += 2)
          for (int v = ch[e[g]] + 1; v <= ch[e[g + 1]]; v++) y ^= (u32)(s + 1) << (2 * v);
        RES.push_back(idOf[canonise(y)]);
      }
    }
}
// ---- per configuration
vector<char> ext;  // does the colouring extend?
vector<double> TC; // tree cost, orders new steps
struct Step {
  int s = -1;        // split, or -1: no step
  vector<short> sel; // swaps
  vector<int> dep;   // their results
};
struct Sol {
  vector<int> ids;
  vector<Step> st;
  int cost = 1 << 30;
};
vector<Step> ST;
vector<int> ref_; // how often a colouring is needed
vector<vector<int>> users;
vector<char> isCon;
int cost;
vector<int> steplist, posIn;
vector<int> stampX; // colourings that depend on the one being proved
int stX = 0;
vector<int> ban;
int banSt = 0;
vector<float> memo;
vector<int> memoSt;
int mst = 0;
vector<float> G; // guide value of unsettled nodes, per colouring
inline bool settled(int z) { return ref_[z] > 0 && (ext[z] || ST[z].s >= 0); }
void incref(int z) {
  if (ref_[z]++ == 0 && ext[z]) cost++;
}
void decref(int z) {
  if (--ref_[z] == 0 && ext[z]) cost--;
}
void link(int v, const Step &S) {
  ST[v] = S;
  for (int z : S.dep) {
    incref(z);
    users[z].push_back(v);
  }
  cost += S.sel.size();
  posIn[v] = steplist.size();
  steplist.push_back(v);
}
void unlink(int v) {
  Step &S = ST[v];
  for (int z : S.dep) {
    decref(z);
    auto &u = users[z];
    for (size_t a = 0; a < u.size(); a++)
      if (u[a] == v) {
        u[a] = u.back();
        u.pop_back();
        break;
      }
  }
  cost -= S.sel.size();
  S.s = -1;
  S.sel.clear();
  S.dep.clear();
  int w = steplist.back();
  steplist[posIn[v]] = w;
  posIn[w] = posIn[v];
  steplist.pop_back();
  posIn[v] = -1;
}
vector<pair<int, Step>> journal;
vector<int> jst;
int jcur = 0;
vector<int> pend;
void touch(int v) {
  if (jst[v] != jcur) {
    jst[v] = jcur;
    journal.push_back({v, ST[v]});
  }
}
void removeStep(int v) {
  if (ST[v].s < 0) return;
  touch(v);
  auto d = ST[v].dep;
  unlink(v);
  if (ref_[v] > 0) pend.push_back(v);
  for (int z : d)
    if (ref_[z] == 0 && !ext[z]) removeStep(z);
}
void undo() {
  for (auto &j : journal)
    if (ST[j.first].s >= 0) unlink(j.first);
  for (auto &j : journal)
    if (j.second.s >= 0) link(j.first, j.second);
}
double noise = 0;
vector<short> mbest;
double wbest;
// cheapest sufficient family for weights w (one per swap); result in mbest,wbest if below lim
static bool bb(const Tab &t, int m, const double *w, double lim, int cap) {
  int ne = t.nel;
  array<u64, 3> full{}, un{};
  for (int j = 0; j < t.nmat; j++) full[j >> 6] |= 1ull << (j & 63);
  static double sm[512];
  int k = 0;
  for (int e = 0; e < ne; e++)
    if (w[e] < INF) {
      sm[k++] = w[e];
      un[0] |= t.cov[e][0];
      un[1] |= t.cov[e][1];
      un[2] |= t.cov[e][2];
    }
  if (k < m || un != full) return false;
  double lb = 0;
  nth_element(sm, sm + m - 1, sm + k);
  for (int a = 0; a < m; a++) lb += sm[a];
  if (lb >= lim) return false;
  bool got = false;
  for (auto &f : t.fam) {
    double q = 0;
    for (int c = 0; c < m && q < lim; c++) q += w[f[c]];
    if (q < lim) {
      lim = q;
      got = true;
      mbest.assign(f.begin(), f.begin() + m);
      wbest = q;
      if (q <= lb * 1.00001) return true;
    }
  }
  if (cap <= 0 && got) return got;
  int nw = (t.nmat + 63) >> 6;
  {
    array<u64, 3> c{};
    vector<short> S;
    double q = 0;
    while (c != full && q < lim) {
      double b = INF;
      int be = -1;
      for (int e = 0; e < ne; e++)
        if (w[e] < INF) {
          int g = 0;
          for (int z = 0; z < nw; z++) g += __builtin_popcountll(t.cov[e][z] & ~c[z]);
          if (g && w[e] / g < b) {
            b = w[e] / g;
            be = e;
          }
        }
      S.push_back(be);
      q += w[be];
      for (int z = 0; z < nw; z++) c[z] |= t.cov[be][z];
    }
    if (c == full) {
      for (size_t a = 0; a < S.size();) {
        array<u64, 3> o{};
        for (size_t b = 0; b < S.size(); b++)
          if (b != a)
            for (int z = 0; z < nw; z++) o[z] |= t.cov[S[b]][z];
        if (o == full) {
          q -= w[S[a]];
          S.erase(S.begin() + a);
        } else a++;
      }
      if (q < lim) {
        lim = q;
        mbest = S;
        wbest = q;
        got = true;
      }
    }
  }
  if (cap <= 0 || lim <= lb * 1.00001) return got;
  int nodes = cap;
  static vector<short> S;
  S.clear();
  static bool no[512];
  for (int e = 0; e < ne; e++) no[e] = w[e] >= INF;
  function<void(array<u64, 3>, double)> go = [&](array<u64, 3> c, double q) {
    if (nodes-- <= 0 || (q + max(0.0, double(m) - S.size()) >= lim && c != full)) return;
    if (c == full) {
      if (q < lim) {
        lim = q;
        mbest = S;
        wbest = q;
        got = true;
      }
      return;
    }
    int bj = -1, bc = 99;
    for (int j = 0; j < t.nmat; j++)
      if (!(c[j >> 6] >> (j & 63) & 1)) {
        int k = 0;
        for (int e : t.by[j]) k += !no[e] && q + w[e] < lim;
        if (k < bc) {
          bc = k;
          bj = j;
          if (k <= 1) break;
        }
      }
    if (bc == 0) return;
    pair<double, int> o[64];
    int k = 0;
    for (int e : t.by[bj])
      if (!no[e]) o[k++] = {w[e], e};
    sort(o, o + k);
    int a = 0;
    for (; a < k; a++) {
      int e = o[a].second;
      if (q + w[e] >= lim) break;
      auto d = c;
      for (int z = 0; z < nw; z++) d[z] |= t.cov[e][z];
      S.push_back(e);
      go(d, q + w[e]);
      S.pop_back();
      no[e] = true;
    }
    for (int b = 0; b < a; b++) no[o[b].second] = false;
  };
  go(array<u64, 3>{}, 0);
  return got;
}
float look(int z) { // one-level estimate of the lines needed to settle z now
  if (memoSt[z] == mst) return memo[z];
  memoSt[z] = mst;
  double best = 1e9;
  for (int s = 0; s < 3; s++) {
    Sp S = SP[3 * (size_t)z + s];
    if (!S.m) continue;
    const int *re = &RES[S.off];
    double q = S.m;
    for (int c = 0; c < S.m && q < best; c++) {
      double b = 1e9;
      for (int j = 0; j < S.m; j++) {
        int y = re[c * S.m + j];
        double w;
        if (stampX[y] == stX || ban[y] == banSt || y == z) continue;
        if (settled(y)) {
          b = 0;
          break;
        }
        if (ext[y]) w = 1;
        else if (TC[y] >= TC[z]) continue;
        else w = G[y];
        if (w < b) b = w;
      }
      q += min(b, 8.0);
    }
    if (q < best) best = q;
  }
  return memo[z] = min<double>(best, 1e9);
}
int limitCost;
bool strict = false;
// finds a step for v, and for everything it needs; false if the cost gets above limitCost
bool prove(int v, int depth) {
  if (ST[v].s >= 0) return true;
  if (depth > 400 || cost > limitCost) return false;
  ++stX;
  ++mst;
  {
    static vector<int> q;
    q.clear();
    q.push_back(v);
    stampX[v] = stX;
    for (size_t a = 0; a < q.size(); a++)
      for (int u : users[q[a]])
        if (stampX[u] != stX) {
          stampX[u] = stX;
          q.push_back(u);
        }
  }
  double best = INF;
  int bs = -1;
  vector<short> bm;
  double w[512];
  for (int s = 0; s < 3; s++) {
    Sp S = SP[3 * (size_t)v + s];
    int m = S.m;
    if (!m) continue;
    const int *re = &RES[S.off];
    int ne = T_[m].nel;
    for (int e = 0; e < ne; e++) {
      int z = re[e];
      if (stampX[z] == stX || ban[z] == banSt) {
        w[e] = INF;
        continue;
      }
      if (settled(z) && (!strict || TC[z] < TC[v])) {
        w[e] = 1;
        continue;
      }
      if (ext[z]) {
        w[e] = 2;
      } else if (TC[z] >= TC[v]) {
        w[e] = INF;
        continue;
      } else if (ref_[z] > 0) w[e] = 1.2;
      else {
        float l = look(z);
        if (l >= 1e8f) {
          w[e] = INF;
          continue;
        }
        w[e] = 1 + l;
      }
      if (noise > 0) w[e] = 1 + (w[e] - 1) * (1 + noise * (un() * 2 - 1));
    }
    if (bb(T_[m], m, w, best, m <= 5 ? 60 : 0)) {
      best = wbest;
      bs = s;
      bm = mbest;
    }
  }
  if (bs < 0) { return false; }
  Step S;
  S.s = bs;
  S.sel = bm;
  const int *re = &RES[SP[3 * (size_t)v + bs].off];
  for (int a : bm) {
    int z = re[a];
    if (find(S.dep.begin(), S.dep.end(), z) == S.dep.end()) S.dep.push_back(z);
  }
  touch(v);
  auto d = S.dep;
  link(v, S);
  sort(d.begin(), d.end(), [](int a, int b) { return TC[a] < TC[b]; });
  for (int z : d)
    if (!ext[z] && ST[z].s < 0 && !prove(z, depth + 1)) return false;
  return true;
}
void clearSol() {
  while (!steplist.empty()) unlink(steplist.back());
}
// the colourings the reducer allows are needed once more each
void setCon(const vector<int> &con, bool on) {
  for (int z : con) {
    if (on) {
      isCon[z] = 1;
      incref(z);
    } else {
      isCon[z] = 0;
      decref(z);
    }
  }
}
Sol save() {
  Sol s;
  s.ids = steplist;
  for (int v : s.ids) s.st.push_back(ST[v]);
  s.cost = cost;
  return s;
}
void load(const Sol &s) {
  clearSol();
  for (size_t a = 0; a < s.ids.size(); a++) link(s.ids[a], s.st[a]);
}
// a solution from nothing
bool construct(const vector<int> &con, double nz, bool shuf) {
  ++jcur;
  journal.clear();
  ++banSt;
  clearSol();
  journal.clear();
  noise = nz;
  vector<int> t;
  for (int z : con)
    if (!ext[z]) t.push_back(z);
  if (shuf) shuffle(t.begin(), t.end(), rng);
  else sort(t.begin(), t.end(), [](int a, int b) { return TC[a] < TC[b]; });
  limitCost = 1 << 29;
  for (int v : t)
    if (!prove(v, 0)) { return false; }
  return true;
}
// drops steps nobody needs
void garbage() {
  bool ch = true;
  while (ch) {
    ch = false;
    for (size_t a = 0; a < steplist.size(); a++)
      if (ref_[steplist[a]] == 0) {
        unlink(steplist[a]);
        ch = true;
        break;
      }
  }
}
const double TEMP = 1.2;
const int EP = 4; // episodes per round
void setGuide(float b) {
  for (int i = 0; i < N; i++) G[i] = TC[i] >= INF ? 1e9f : (float)min(1e4, pow(TC[i], b));
}
Sol improve(Sol cur, double secs, double temp0) {
  double t0 = now();
  load(cur);
  Sol best = cur;
  long it = 0;
  double temp = temp0;
  int since = 0;
  while (!steplist.empty()) {
    if ((it++ & 15) == 0) {
      double f = (now() - t0) / secs;
      if (f >= 1) break;
      temp = temp0 * (1 - f);
      if ((it & 1023) == 1) setGuide(0.25 + 0.6 * un());
    }
    if (++since > 6000) {
      load(best);
      since = 0;
    }
    ++jcur;
    journal.clear();
    pend.clear();
    ++banSt;
    int c0 = cost;
    noise = un() < 0.3 ? 0 : un() * 0.8;
    double k = un();
    int ns = steplist.size();
    if (k < 0.35) { // ban one non-allowed colouring and rebuild its users
      int v = steplist[rng() % ns];
      auto &d = ST[v].dep;
      int z = un() < 0.5 ? v : d[rng() % d.size()];
      if (isCon[z]) continue;
      if ((int)users[z].size() > 12) continue;
      ban[z] = banSt;
      auto u = users[z];
      for (int x : u) removeStep(x);
    } else if (k < 0.75) {
      int v = steplist[rng() % ns];
      int q = 1 + rng() % 6;
      vector<int> S{v};
      for (size_t a = 0; a < S.size() && (int)S.size() < q; a++) {
        auto d = ST[S[a]].dep;
        auto &u = users[S[a]];
        d.insert(d.end(), u.begin(), u.end());
        shuffle(d.begin(), d.end(), rng);
        for (int x : d)
          if (ST[x].s >= 0 && (int)S.size() < q && find(S.begin(), S.end(), x) == S.end()) S.push_back(x);
      }
      for (int x : S) removeStep(x);
    } else {
      int q = 1 + rng() % 8;
      if (un() < 0.05) q = 1 + ns / 4;
      vector<int> S;
      for (int a = 0; a < q; a++) S.push_back(steplist[rng() % ns]);
      for (int x : S) removeStep(x);
    }
    double thr = c0 + (temp > 0 ? -temp * log(un() + 1e-12) : 0);
    limitCost = (int)floor(thr);
    if (un() < 0.5) shuffle(pend.begin(), pend.end(), rng);
    else sort(pend.begin(), pend.end(), [](int a, int b) { return TC[a] < TC[b]; });
    bool ok = true;
    auto P = pend;
    for (int v : P)
      if (ref_[v] > 0 && ST[v].s < 0 && !prove(v, 0)) {
        ok = false;
        break;
      }
    if (ok && cost <= limitCost) {
      if (cost < best.cost) {
        best = save();
        since = 0;
      }
    } else undo();
  }
  return best;
}
struct Red { // a reducer
  int just;  // lines that justify it
  bool merge;
  vector<int> lab;
  vector<pair<int, int>> X;
  vector<int> con;
  double score; // estimate of the cost
  int lb;       // no certificate has fewer extensions and swaps
  Sol sol;
};
string word(u32 x) {
  string s;
  for (int i = 0; i < R; i++) s += "abcd"[(x >> (2 * i)) & 3];
  return s;
}
int main(int c, char **v) {
  if (c != 4) return fprintf(stderr, "usage: merge_chain_search INPUT OUTPUT SECONDS\n"), 2;
  ifstream f(v[1]);
  FILE *out = fopen(v[2], "a");
  double secs = atof(v[3]);
  if (!(f >> R) || !out) return fprintf(stderr, "cannot read INPUT or write OUTPUT\n"), 2;
  mktab();
  gen(1, 0, 1);
  N = code.size();
  for (int i = 0; i < N; i++) idOf[code[i]] = i;
  mkres();
  ST.resize(N);
  ref_.assign(N, 0);
  users.resize(N);
  isCon.assign(N, 0);
  posIn.assign(N, -1);
  stampX.assign(N, 0);
  ban.assign(N, 0);
  memo.assign(N, 0);
  memoSt.assign(N, 0);
  G.assign(N, 0);
  jst.assign(N, 0);
  int idx, n, nm, nx;
  const int r = R;
  while (f >> idx >> n >> nm >> nx) {
    vector<vector<int>> adj(n + 1);
    for (int i = 1; i <= n; i++) {
      int d;
      f >> d;
      adj[i].resize(d);
      for (auto &x : adj[i]) f >> x;
    }
    vector<Red> given(nm + nx);
    for (int q = 0; q < nm + nx; q++) {
      Red &z = given[q];
      z.merge = q < nm;
      f >> z.just;
      if (z.merge) z.lab.resize(r);
      for (auto &x : z.lab) f >> x;
      if (!z.merge) {
        int k;
        f >> k;
        z.X.resize(k);
        for (auto &e : z.X) f >> e.first >> e.second;
      }
    }
    double t0 = now();
    rng.seed(idx);
    int K = n - r;
    // does the ring colouring x extend to the free completion with the edges X collapsed?
    auto solver = [&](const vector<pair<int, int>> &X, u32 x) -> bool {
      vector<int> p(n + 1);
      iota(p.begin(), p.end(), 0);
      function<int(int)> fd = [&](int a) { return p[a] == a ? a : p[a] = fd(p[a]); };
      for (auto &e : X) p[fd(e.first)] = fd(e.second);
      vector<int> col(n + 1, -1);
      for (int i = 1; i <= r; i++) {
        int a = fd(i), q = (x >> (2 * (i - 1))) & 3;
        if (col[a] >= 0 && col[a] != q) return false;
        col[a] = q;
      }
      vector<vector<int>> nb(n + 1);
      for (int i = 1; i <= n; i++)
        for (int j : adj[i]) {
          int a = fd(i), b = fd(j);
          if (a != b) nb[a].push_back(b);
        }
      for (int i = 1; i <= n; i++)
        if (fd(i) == i && col[i] >= 0)
          for (int j : nb[i])
            if (col[j] == col[i]) return false;
      function<bool()> rec = [&]() -> bool {
        int bv = -1, bf = 0, bn = 9;
        for (int i = 1; i <= n; i++)
          if (fd(i) == i && col[i] < 0) {
            int fb = 0;
            for (int j : nb[i])
              if (col[j] >= 0) fb |= 1 << col[j];
            int q = 4 - __builtin_popcount(fb);
            if (q < bn) {
              bn = q;
              bv = i;
              bf = fb;
            }
          }
        if (bv < 0) return true;
        for (int q = 0; q < 4; q++)
          if (!(bf >> q & 1)) {
            col[bv] = q;
            if (rec()) return true;
          }
        col[bv] = -1;
        return false;
      };
      return rec();
    };
    ext.assign(N, 0);
    {
      vector<int> ord;
      vector<char> seen(n + 1, 0);
      ord.push_back(r + 1);
      seen[r + 1] = 1;
      for (size_t q = 0; q < ord.size(); q++)
        for (int w : adj[ord[q]])
          if (w > r && !seen[w]) {
            seen[w] = 1;
            ord.push_back(w);
          }
      for (int i = 0; i < N; i++) {
        int col[40];
        memset(col, -1, sizeof col);
        for (int q = 0; q < r; q++) col[q + 1] = (code[i] >> (2 * q)) & 3;
        function<bool(int)> rec = [&](int q) {
          if (q == K) return true;
          int u = ord[q], fb = 0;
          for (int w : adj[u])
            if (col[w] >= 0) fb |= 1 << col[w];
          for (int x = 0; x < 4; x++)
            if (!(fb >> x & 1)) {
              col[u] = x;
              if (rec(q + 1)) return true;
            }
          col[u] = -1;
          return false;
        };
        ext[i] = rec(0);
      }
    }
    // tree costs: first the closure (order of removal), then improvement
    TC.assign(N, INF);
    for (int i = 0; i < N; i++)
      if (ext[i]) TC[i] = 1;
    for (int sw = 0; sw < 40; sw++) {
      vector<double> D = TC;
      bool ch = false;
      for (int i = 0; i < N; i++)
        if (!ext[i]) {
          double b = TC[i];
          for (int s = 0; s < 3; s++) {
            Sp S = SP[3 * (size_t)i + s];
            int m = S.m;
            if (!m) continue;
            double w[512];
            const int *re = &RES[S.off];
            for (int e = 0; e < T_[m].nel; e++) w[e] = TC[re[e]] >= INF ? INF : 1 + 1.0001 * TC[re[e]];
            if (bb(T_[m], m, w, b * 0.999, TC[i] >= INF ? 200 : 0)) b = min(b, wbest);
          }
          if (b < TC[i]) {
            D[i] = b;
            ch = true;
          }
        }
      TC.swap(D);
      if (!ch) break;
    }
    // the least m of a split that can work
    vector<int> minm(N, 99);
    for (int i = 0; i < N; i++)
      for (int s = 0; s < 3; s++) {
        Sp S = SP[3 * (size_t)i + s];
        if (!S.m) continue;
        Tab &t = T_[S.m];
        array<u64, 3> a{};
        for (int e = 0; e < t.nel; e++) {
          int z = RES[S.off + e];
          if (TC[z] < INF && z != i)
            for (int q = 0; q < 3; q++) a[q] |= t.cov[e][q];
        }
        int g = 0;
        for (int q = 0; q < 3; q++) g += __builtin_popcountll(a[q]);
        if (g == t.nmat) minm[i] = min(minm[i], S.m);
      }
    vector<Red> L;
    auto addR = [&](Red q) {
      q.score = 0;
      q.lb = 0;
      for (int i : q.con) {
        if (TC[i] >= INF) return;
        q.score += ext[i] ? 1 : pow(TC[i], 0.45);
        q.lb += ext[i] ? 1 : minm[i];
      }
      L.push_back(move(q));
    };
    for (Red &q : given) {
      for (int i = 0; i < N; i++) {
        u32 x = code[i];
        bool o = true;
        if (q.merge)
          for (int a = 0; a < r && o; a++) o = ((x >> (2 * a)) & 3) == ((x >> (2 * q.lab[a])) & 3);
        else o = solver(q.X, x);
        if (o) q.con.push_back(i);
      }
      addR(q);
    }
    sort(L.begin(), L.end(), [](const Red &a, const Red &b) { return a.score < b.score; });
    setGuide(0.5);
    double tq = now();
    // quick proof of the promising reducers, then rounds of improvement with halving
    vector<Red> P;
    for (size_t a = 0; a < L.size(); a++) {
      Red &q = L[a];
      if (now() - tq > secs * 0.2 && q.merge) continue;
      setCon(q.con, true);
      for (int t = 0; t < 3; t++) {
        setGuide(t == 0 ? 0.5 : t == 1 ? 0.3 : 0.8);
        strict = t == 0;
        bool okc = construct(q.con, t ? 0.2 : 0, t == 2);
        strict = false;
        if (okc) {
          garbage();
          if (cost < q.sol.cost) q.sol = save();
        }
      }
      clearSol();
      setCon(q.con, false);
      if (q.sol.cost < (1 << 30)) P.push_back(q);
    }
    auto byc = [](const Red &a, const Red &b) { return a.sol.cost + a.just < b.sol.cost + b.just; };
    sort(P.begin(), P.end(), byc);
    size_t keep = 24;
    if (P.size() > keep) P.resize(keep);
    double left = secs * 0.8;
    int rounds = 4;
    for (int q = 0; q < rounds && P.size(); q++) {
      double each = left / rounds / P.size();
      if (P.size() == 1) each = left * (rounds - q) / rounds;
      for (auto &z : P) {
        if (z.sol.cost <= z.lb) continue;
        setCon(z.con, true);
        double el = each / EP;
        for (int ep = 0; ep < EP; ep++) {
          Sol st = z.sol;
          double u = un();
          if (ep || q) { // fresh starts, or the best one with a large part torn out
            if (u < 0.5) {
              for (int tr = 0; tr < 3; tr++) {
                setGuide(0.25 + 0.6 * un());
                bool ok = construct(z.con, 0.2 + 0.6 * un(), un() < 0.7);
                if (ok) {
                  garbage();
                  st = save();
                  break;
                }
              }
            } else if (u < 0.8) {
              load(z.sol);
              ++jcur;
              journal.clear();
              pend.clear();
              ++banSt;
              double fr = 0.2 + 0.6 * un();
              auto L0 = steplist;
              for (int x : L0)
                if (un() < fr) removeStep(x);
              noise = 0.8;
              setGuide(0.25 + 0.6 * un());
              limitCost = 1 << 29;
              shuffle(pend.begin(), pend.end(), rng);
              bool ok = true;
              auto P = pend;
              for (int v : P)
                if (ref_[v] > 0 && ST[v].s < 0 && !prove(v, 0)) {
                  ok = false;
                  break;
                }
              if (ok) {
                garbage();
                st = save();
              } else undo();
            }
          }
          Sol b = improve(st, el, TEMP);
          if (b.cost < z.sol.cost) z.sol = b;
          if (z.sol.cost <= z.lb) break;
        }
        clearSol();
        setCon(z.con, false);
      }
      sort(P.begin(), P.end(), byc);
      if (P.size() == 1) break;
      P.resize(max<size_t>(1, q == rounds - 2 ? 1 : (P.size() + 2) / 3));
    }
    if (P.empty()) {
      printf("%d: nothing found with %d merges and %d contracts\n", idx, nm, nx);
      fflush(stdout);
      continue;
    }
    Red &z = P[0];
    setCon(z.con, true);
    load(z.sol);
    // output in a valid order
    vector<int> ord;
    set<int> done;
    function<void(int)> dfs = [&](int x) {
      if (ext[x] || done.count(x)) return;
      done.insert(x);
      for (int y : ST[x].dep) dfs(y);
      ord.push_back(x);
    };
    for (int x : steplist) dfs(x);
    string s = "{\"config\":" + to_string(idx);
    if (z.merge) {
      s += ",\"merge\":[";
      bool ff = true;
      for (int a = 0; a < r; a++) {
        string b;
        int k = 0;
        for (int q = a; q < r; q++)
          if (z.lab[q] == a && (q == a || z.lab[q] != q)) { b += (k++ ? "," : "") + to_string(q + 1); }
        if (k > 1 && z.lab[a] == a) {
          s += (ff ? "[" : ",[") + b + "]";
          ff = false;
        }
      }
      s += "]";
    } else {
      s += ",\"contract\":[";
      for (size_t a = 0; a < z.X.size(); a++)
        s += (a ? ",[" : "[") + to_string(z.X[a].first) + "," + to_string(z.X[a].second) + "]";
      s += "]";
    }
    s += ",\"steps\":[";
    bool f1 = true;
    for (int x : ord) {
      Step &S = ST[x];
      Sp sp = SP[3 * (size_t)x + S.s];
      int ch[16], q = 0;
      for (int a = 0; a < R; a++) {
        int c1 = (code[x] >> (2 * a)) & 3, c2 = (code[x] >> (2 * ((a + 1) % R))) & 3;
        if ((c1 == 0 || c1 == S.s + 1) != (c2 == 0 || c2 == S.s + 1)) ch[q++] = a + 1;
      }
      string o = "bcd";
      char d = "bcd"[S.s];
      o.erase(o.find(d), 1);
      s += string(f1 ? "" : ",") + "{\"k\":\"" + word(code[x]) + "\",\"split\":\"a" + d + "|" + o + "\",\"chords\":[";
      f1 = false;
      bool f2 = true;
      for (int e : S.sel) {
        s += string(f2 ? "" : ",") + "[";
        for (int h : T_[sp.m].D[e]) s += to_string(ch[h]) + ",";
        s += "\"" + word(code[RES[sp.off + e]]) + "\"]";
        f2 = false;
      }
      s += "]}";
    }
    s += "]}";
    fprintf(out, "%s\n", s.c_str());
    fflush(out);
    printf("%d: %s, %d lines and %d for the reducer, %.0f s\n", idx, z.merge ? "merge" : "contract", cost, z.just,
           now() - t0);
    fflush(stdout);
    clearSol();
    setCon(z.con, false);
  }
}
