* def fun_name(n:int) -> None:

* range(start,stop, step) 
    - start tells you where to begin, stop tells you the excluded boundary, and step tells you the direction and increment.
    - range(0, 5, 1)	0, 1, 2, 3, 4	Start at 0, increase by 1, stop before 5
    - range(5, 0, -1)	5, 4, 3, 2, 1	Start at 5, decrease by 1, stop before 0
    - range(2, 11, 2)	2, 4, 6, 8, 10	Start at 2, increase by 2, stop before 11

### 1. The Setup: Division with Remainder

Imagine you divide a larger whole number $a$ by a smaller whole number $b$. You get a quotient $q$ (how many times $b$ fits into $a$) and a remainder $r$ (what is left over).

We write this relationship as:
$$a = q \times b + r$$

If we rearrange this equation to solve for the remainder $r$, we get:
$$r = a - q \times b$$

---

### 2. Part One: Common divisors of $a$ and $b$ also divide $r$

Suppose there is a number $d$ that divides both $a$ and $b$ evenly (with no remainder).

* Because $d$ divides $a$, we can write $a$ as a multiple of $d$: **$a = d \times m$** (for some whole number $m$).
* Because $d$ divides $b$, we can write $b$ as a multiple of $d$: **$b = d \times n$** (for some whole number $n$).

Now, let's plug those into our remainder equation ($r = a - q \times b$):
$$r = (d \times m) - q \times (d \times n)$$

Notice that $d$ is in both parts of the subtraction. Using the distributive property, we can factor $d$ out:
$$r = d \times (m - q \times n)$$

Since $m$, $q$, and $n$ are all whole numbers, $(m - q \times n)$ is just some whole number. This proves that $r$ is a direct multiple of $d$, meaning **$d$ divides $r$ evenly**.

---

### 3. Part Two: Common divisors of $b$ and $r$ also divide $a$

Now let's work backward. Suppose a number $d$ divides both $b$ and $r$ evenly.

* Because $d$ divides $b$, **$b = d \times n$**.
* Because $d$ divides $r$, **$r = d \times k$** (for some whole number $k$).

Let's plug those into our original division equation ($a = q \times b + r$):
$$a = q \times (d \times n) + (d \times k)$$

Again, $d$ appears in both parts of the addition, so we factor $d$ out:
$$a = d \times (q \times n + k)$$

Since $(q \times n + k)$ is a whole number, $a$ is a multiple of $d$. This proves that **$d$ divides $a$ evenly**.

Therefore, a and b have exactly the same common divisors as b and r. Their GCD is unchanged.

Remember the relationship:
\[
LCM(a,b)=\frac{|a\times b|}{GCD(a,b)}
\]