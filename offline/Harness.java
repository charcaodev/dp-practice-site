import java.io.*;
import java.lang.reflect.Array;
import java.nio.charset.StandardCharsets;
import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode() {}
    TreeNode(int val) { this(val, null, null); }
    TreeNode(int val, TreeNode left, TreeNode right) {
        this.val = val; this.left = left; this.right = right;
    }
}

class ListNode {
    int val;
    ListNode next;
    ListNode() {}
    ListNode(int val) { this(val, null); }
    ListNode(int val, ListNode next) { this.val = val; this.next = next; }
}

class Harness {
    static final BufferedReader input = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
    static String line() throws IOException { return input.readLine(); }
    static int integer() throws IOException { return Integer.parseInt(line()); }
    static long wide() throws IOException { return Long.parseLong(line()); }
    static double real() throws IOException { return Double.parseDouble(line()); }
    static String string() throws IOException {
        return new String(HexFormat.of().parseHex(line()), StandardCharsets.UTF_8);
    }
    interface Read<T> { T get() throws IOException; }
    static <T> T array(Class<?> component, Read<?> read) throws IOException {
        Object data = Array.newInstance(component, integer());
        for (int i = 0; i < Array.getLength(data); i++) Array.set(data, i, read.get());
        @SuppressWarnings("unchecked") T typed = (T) data;
        return typed;
    }
    static TreeNode tree() throws IOException {
        int size = integer();
        if (size == 0) return null;
        String first = line();
        if (first.equals("_")) return null;
        TreeNode root = new TreeNode(Integer.parseInt(first));
        Queue<TreeNode> queue = new ArrayDeque<>();
        queue.add(root);
        for (int i = 1; i < size;) {
            TreeNode parent = queue.remove();
            String left = line(); i++;
            if (!left.equals("_")) {
                parent.left = new TreeNode(Integer.parseInt(left)); queue.add(parent.left);
            }
            if (i < size) {
                String right = line(); i++;
                if (!right.equals("_")) {
                    parent.right = new TreeNode(Integer.parseInt(right)); queue.add(parent.right);
                }
            }
        }
        return root;
    }
    static ListNode list() throws IOException {
        int size = integer();
        ListNode head = new ListNode(), tail = head;
        for (int i = 0; i < size; i++) tail = tail.next = new ListNode(integer());
        return head.next;
    }
    static void link(ListNode head, int pos) {
        if (head == null || pos < 0) return;
        ListNode tail = head, entry = head;
        while (tail.next != null) tail = tail.next;
        for (int i = 0; i < pos; i++) entry = entry.next;
        tail.next = entry;
    }
    static String quote(String s) {
        StringBuilder out = new StringBuilder("\"");
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (c == '"' || c == '\\') out.append('\\').append(c);
            else if (c < 32) out.append(String.format("\\u%04x", (int)c));
            else out.append(c);
        }
        return out.append('"').toString();
    }
    static String json(Object value) {
        if (value == null) return "null";
        if (value instanceof Double d && !Double.isFinite(d)) return "null";
        if (value instanceof Float f && !Float.isFinite(f)) return "null";
        if (value instanceof Number || value instanceof Boolean) return value.toString();
        if (value instanceof CharSequence) return quote(value.toString());
        if (value instanceof ListNode node) {
            List<Integer> values = new ArrayList<>();
            Set<ListNode> seen = Collections.newSetFromMap(new IdentityHashMap<>());
            while (node != null) {
                if (!seen.add(node)) throw new IllegalArgumentException("Returned list has a cycle");
                values.add(node.val); node = node.next;
            }
            return json(values);
        }
        if (value instanceof TreeNode root) {
            List<Integer> values = new ArrayList<>();
            List<TreeNode> queue = new ArrayList<>();
            Set<TreeNode> seen = Collections.newSetFromMap(new IdentityHashMap<>());
            queue.add(root);
            for (int i = 0; i < queue.size(); i++) {
                TreeNode node = queue.get(i);
                values.add(node == null ? null : node.val);
                if (node != null) {
                    if (!seen.add(node)) throw new IllegalArgumentException("Returned tree repeats a node");
                    queue.add(node.left); queue.add(node.right);
                }
            }
            while (!values.isEmpty() && values.get(values.size() - 1) == null) values.remove(values.size() - 1);
            return json(values);
        }
        StringJoiner items = new StringJoiner(",", "[", "]");
        if (value.getClass().isArray()) {
            for (int i = 0; i < Array.getLength(value); i++) items.add(json(Array.get(value, i)));
        } else if (value instanceof Iterable<?> iterable) {
            for (Object item : iterable) items.add(json(item));
        } else throw new IllegalArgumentException("Unsupported return type: " + value.getClass());
        return items.toString();
    }
    public static void main(String[] args) throws IOException {
        try (PrintWriter results = new PrintWriter(new OutputStreamWriter(new FileOutputStream(args[0]), StandardCharsets.UTF_8), true)) {
            int cases = integer();
            for (int i = 0; i < cases; i++) {
                // ARGUMENTS
                ByteArrayOutputStream logs = new ByteArrayOutputStream();
                PrintStream stdout = System.out;
                System.setOut(new PrintStream(logs, true, StandardCharsets.UTF_8));
                long start = System.nanoTime();
                String output = "null", error = "null";
                try {
                    // CALL
                } catch (Throwable exception) {
                    error = quote(exception.toString());
                } finally {
                    System.setOut(stdout);
                }
                String printed = logs.toString(StandardCharsets.UTF_8);
                results.println("{\"o\":" + output + ",\"err\":" + error + ",\"ms\":" +
                    (System.nanoTime() - start) / 1e6 + ",\"logs\":" +
                    quote(printed.substring(Math.max(0, printed.length() - 3000))) + "}");
            }
        }
    }
}
