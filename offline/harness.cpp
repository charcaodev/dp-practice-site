#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <deque>
#include <fstream>
#include <functional>
#include <iomanip>
#include <iostream>
#include <limits>
#include <map>
#include <numeric>
#include <optional>
#include <queue>
#include <set>
#include <sstream>
#include <stack>
#include <stdexcept>
#include <string>
#include <tuple>
#include <type_traits>
#include <unordered_map>
#include <unordered_set>
#include <utility>
#include <vector>

using namespace std;

struct TreeNode {
    int val;
    TreeNode *left, *right;
    TreeNode(int val = 0, TreeNode *left = nullptr, TreeNode *right = nullptr)
        : val(val), left(left), right(right) {}
};

struct ListNode {
    int val;
    ListNode *next;
    ListNode(int val = 0, ListNode *next = nullptr) : val(val), next(next) {}
};

namespace judge {
string line() {
    string text;
    if (!getline(cin, text)) throw runtime_error("Missing test input");
    return text;
}
int integer() { return stoi(line()); }
long long wide() { return stoll(line()); }
double real() { return stod(line()); }
string readString() {
    string hex = line(), value;
    for (size_t i = 0; i < hex.size(); i += 2)
        value += static_cast<char>(stoi(hex.substr(i, 2), nullptr, 16));
    return value;
}
template<class Read> auto array(Read read) {
    vector<decltype(read())> data;
    int size = integer();
    data.reserve(size);
    for (int i = 0; i < size; ++i) data.push_back(read());
    return data;
}
TreeNode* treeNode() {
    auto value = line();
    return value == "_" ? nullptr : new TreeNode(stoi(value));
}
TreeNode* tree() {
    int size = integer();
    if (!size) return nullptr;
    auto root = treeNode();
    if (!root) return nullptr;
    queue<TreeNode*> pending;
    pending.push(root);
    for (int i = 1; i < size;) {
        auto node = pending.front();
        pending.pop();
        if ((node->left = treeNode())) pending.push(node->left);
        if (++i < size) {
            if ((node->right = treeNode())) pending.push(node->right);
            ++i;
        }
    }
    return root;
}
ListNode* list() {
    int size = integer();
    ListNode sentinel, *tail = &sentinel;
    for (int i = 0; i < size; ++i) tail = tail->next = new ListNode(integer());
    return sentinel.next;
}
void link(ListNode *head, int pos) {
    if (!head || pos < 0) return;
    auto tail = head, entry = head;
    while (tail->next) tail = tail->next;
    for (int i = 0; i < pos; ++i) entry = entry->next;
    tail->next = entry;
}
string json(const string& text) {
    ostringstream out;
    out << '"';
    for (unsigned char c : text) {
        if (c == '"' || c == '\\') out << '\\' << c;
        else if (c < 32) out << "\\u" << hex << setw(4) << setfill('0') << int(c);
        else out << c;
    }
    out << '"';
    return out.str();
}
string json(bool value) { return value ? "true" : "false"; }
template<class T> string json(T value) requires is_integral_v<T> { return to_string(value); }
template<class T> string json(T value) requires is_floating_point_v<T> {
    if (!isfinite(value)) return "null";
    ostringstream out;
    out << setprecision(numeric_limits<T>::max_digits10) << value;
    return out.str();
}
template<class T> string json(const optional<T>& value) {
    return value ? json(*value) : "null";
}
template<class T> string json(const vector<T>& values) {
    string out = "[";
    for (size_t i = 0; i < values.size(); ++i) {
        if (i) out += ',';
        out += json(values[i]);
    }
    return out + ']';
}
string json(ListNode* node) {
    vector<int> values;
    unordered_set<ListNode*> seen;
    while (node) {
        if (!seen.insert(node).second) throw runtime_error("Returned list has a cycle");
        values.push_back(node->val);
        node = node->next;
    }
    return json(values);
}
string json(TreeNode* root) {
    vector<optional<int>> values;
    vector<TreeNode*> queue{root};
    unordered_set<TreeNode*> seen;
    for (size_t i = 0; i < queue.size(); ++i) {
        auto node = queue[i];
        if (!node) {
            values.push_back(nullopt);
            continue;
        }
        if (!seen.insert(node).second) throw runtime_error("Returned tree repeats a node");
        values.push_back(node->val);
        queue.push_back(node->left);
        queue.push_back(node->right);
    }
    while (!values.empty() && !values.back()) values.pop_back();
    return json(values);
}
}

// SOLUTION

int main(int argc, char** argv) {
    if (argc != 2) return 1;
    ofstream results(argv[1]);
    int cases = judge::integer();
    for (int i = 0; i < cases; ++i) {
        // ARGUMENTS
        ostringstream printed;
        auto stdoutBuffer = cout.rdbuf(printed.rdbuf());
        auto start = chrono::steady_clock::now();
        string output = "null", error = "null";
        try {
            // CALL
        } catch (const exception& failure) {
            error = judge::json(string(failure.what()));
        } catch (...) {
            error = judge::json(string("Unknown C++ exception"));
        }
        cout.rdbuf(stdoutBuffer);
        auto ms = chrono::duration<double, milli>(chrono::steady_clock::now() - start).count();
        auto logs = printed.str();
        if (logs.size() > 3000) logs.erase(0, logs.size() - 3000);
        results << "{\"o\":" << output << ",\"err\":" << error << ",\"ms\":" << ms
                << ",\"logs\":" << judge::json(logs) << "}" << endl;
    }
}
