# Pre-Order, Post-Order, and In-Order Traversal

Tree traversals define **when** you visit the current node relative to its subtrees. Master all three — they appear in nearly every tree interview.

## Summary Table

| Traversal | Order | Common uses |
|-----------|-------|-------------|
| **Pre-order** | Node → Left → Right | Copy tree, serialize, prefix expressions |
| **In-order** | Left → Node → Right | BST sorted output |
| **Post-order** | Left → Right → Node | Delete tree, postfix, compute subtree values |
| **Level-order** | By depth (BFS) | Level-wise processing |

## Recursive Implementations

```python
from typing import List, Optional
from shared.tree import TreeNode


def preorder(root: Optional[TreeNode]) -> List[int]:
    if root is None:
        return []
    return [root.val] + preorder(root.left) + preorder(root.right)


def inorder(root: Optional[TreeNode]) -> List[int]:
    if root is None:
        return []
    return inorder(root.left) + [root.val] + inorder(root.right)


def postorder(root: Optional[TreeNode]) -> List[int]:
    if root is None:
        return []
    return postorder(root.left) + postorder(root.right) + [root.val]
```

## Iterative Pre-Order (Stack)

```python
def preorder_iterative(root: Optional[TreeNode]) -> List[int]:
    if root is None:
        return []
    result: List[int] = []
    stack = [root]
    while stack:
        node = stack.pop()
        result.append(node.val)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return result
```

## Iterative In-Order (Stack)

```python
def inorder_iterative(root: Optional[TreeNode]) -> List[int]:
    result: List[int] = []
    stack: list[TreeNode] = []
    node = root
    while stack or node:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        result.append(node.val)
        node = node.right
    return result
```

## Iterative Post-Order

**Two-stack method** or reverse modified pre-order (root, right, left → reverse).

```python
def postorder_iterative(root: Optional[TreeNode]) -> List[int]:
    if root is None:
        return []
    stack = [root]
    result: List[int] = []
    while stack:
        node = stack.pop()
        result.append(node.val)
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
    return result[::-1]
```

## Morris Traversal (O(1) Space In-Order)

Advanced — uses threaded tree concept; good to mention, rarely required to code fully.

```python
def morris_inorder(root: Optional[TreeNode]) -> List[int]:
    result: List[int] = []
    node = root
    while node:
        if node.left is None:
            result.append(node.val)
            node = node.right
        else:
            pred = node.left
            while pred.right and pred.right != node:
                pred = pred.right
            if pred.right is None:
                pred.right = node
                node = node.left
            else:
                pred.right = None
                result.append(node.val)
                node = node.right
    return result
```

## Expression Tree Example

Expression tree for `(3 + 4) * 2`:

```
      *
     / \
    +   2
   / \
  3   4
```

| Traversal | Output |
|-----------|--------|
| Pre-order | `* + 3 4 2` (prefix) |
| In-order | `3 + 4 * 2` (needs parens for general in-order) |
| Post-order | `3 4 + 2 *` (postfix) |

## When to Use Each in Interviews

### Pre-order
- Clone tree: `new_node = TreeNode(node.val); clone children`
- Serialize to string/list with structure markers

### In-order
- Validate BST (must be strictly increasing)
- Kth smallest/largest with early stop

### Post-order
- **Bottom-up** computations: height, diameter, subtree sum
- Free nodes after processing children (delete tree)

```python
def tree_height_postorder(root: Optional[TreeNode]) -> int:
    if root is None:
        return -1
    left_h = tree_height_postorder(root.left)
    right_h = tree_height_postorder(root.right)
    return 1 + max(left_h, right_h)
```

## Complexity

| Traversal | Time | Space |
|-----------|------|-------|
| All standard DFS | O(n) | O(h) stack |
| Morris in-order | O(n) | O(1) |
| Level-order BFS | O(n) | O(w) queue |

## Mnemonic

> **PRE** = Process before children  
> **IN** = Process between left and right  
> **POST** = Process after children
