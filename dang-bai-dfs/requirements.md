# # 🟢 Bài 1: Count Leaf Nodes
## 📌 Requirement
Cho một cây nhị phân `root`, hãy đếm số **leaf node**.
👉 Leaf node là node không có con trái và con phải.
---
## 🧠 Input
- `root`: TreeNode
---
## 📤 Output
- Trả về số lượng leaf nodes
---

## 📌 Example


Input:
1
/
2 3
/
4 5

Output:
3
(4, 5, 3 là leaf)


---

## 💡 Hint

- Dùng DFS (đệ quy hoặc stack)
- Nếu `node.left == None and node.right == None` → tăng count

---

---

# 🟡 Bài 2: Maximum Depth of Binary Tree

## 📌 Requirement

Tính **độ sâu lớn nhất** của cây nhị phân.

👉 Depth = số node trên đường dài nhất từ root đến leaf.

---

## 🧠 Input

- `root`: TreeNode

---

## 📤 Output

- Trả về độ sâu lớn nhất của cây

---

## 📌 Example


Input:
1
/
2 3
/
4

Output:
3
(1 → 2 → 4)


---

## 💡 Hint

- DFS
- depth = `1 + max(depth(left), depth(right))`

---

---

# 🔴 Bài 3: Path Sum (Root to Leaf)

## 📌 Requirement

Cho cây nhị phân và số nguyên `targetSum`.

👉 Kiểm tra xem có tồn tại **đường đi từ root → leaf** sao cho tổng bằng `targetSum` hay không.

---

## 🧠 Input

- `root`: TreeNode
- `targetSum`: int

---

## 📤 Output

- `True` nếu tồn tại đường đi
- `False` nếu không tồn tại

---

## 📌 Example


Input:
5
/
4 8
/ /
11 13 4
/
7 2

targetSum = 22

Output:
True
(5 → 4 → 11 → 2)


---

## 💡 Hint

- DFS + giảm dần `targetSum`
- Khi tới leaf: kiểm tra `targetSum == node.val`

---