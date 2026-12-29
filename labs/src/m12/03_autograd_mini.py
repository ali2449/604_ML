# title: 3. How autograd works: a tiny automatic-differentiation engine
import math

class Value:
    """A number that remembers how it was computed, so it can compute its own gradient."""
    def __init__(self, data, parents=(), op=""):
        self.data, self.grad, self._parents, self.op = data, 0.0, parents, op
        self._backward = lambda: None

    def __add__(self, other):
        other = other if isinstance(other, Value) else Value(other)
        out = Value(self.data + other.data, (self, other), "+")
        def _backward():
            self.grad += out.grad
            other.grad += out.grad
        out._backward = _backward
        return out

    def __mul__(self, other):
        other = other if isinstance(other, Value) else Value(other)
        out = Value(self.data * other.data, (self, other), "*")
        def _backward():
            self.grad += other.data * out.grad
            other.grad += self.data * out.grad
        out._backward = _backward
        return out

    def tanh(self):
        t = math.tanh(self.data)
        out = Value(t, (self,), "tanh")
        def _backward():
            self.grad += (1 - t ** 2) * out.grad
        out._backward = _backward
        return out

    def backward(self):
        order, seen = [], set()
        def visit(v):
            if v not in seen:
                seen.add(v)
                for p in v._parents:
                    visit(p)
                order.append(v)
        visit(self)
        self.grad = 1.0
        for v in reversed(order):
            v._backward()

# y = tanh(w1*x1 + w2*x2 + b): the same thing loss.backward() does in PyTorch
x1, x2 = Value(2.0), Value(-1.0)
w1, w2, b = Value(0.5), Value(1.5), Value(0.2)
y = (w1 * x1 + w2 * x2 + b).tanh()
y.backward()
print(f"y = {y.data:.4f}")
print(f"dy/dw1 = {w1.grad:.4f}, dy/dw2 = {w2.grad:.4f}, dy/db = {b.grad:.4f}")
