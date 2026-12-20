# The Greedy Pizza Eater

You are at an unlimited pizza buffet, and there is a straight line of differently sized pizza slices.

You must select exactly k slices. Selecting fewer is not permitted, even if that would give a larger total.

There is a strict buffet rule: Selecting a slice makes its immediate neighbors in the original line unavailable. You cannot select adjacent slices.

Adjacency is determined by the original positions: two slices are adjacent when their indices differ by 1. Removing slices does not create new adjacency. The line is not circular.

Given the required number of slices (k) and an array containing the size/value of each slice (slices), return the maximum total size obtainable by selecting exactly k nonadjacent slices.

## The Educational Challenge

This kata explores why simple greedy algorithms can fail and how to overcome that.

### The Greedy Trap

A beginner's instinct might be to repeatedly select the largest available slice. Consider k = 2 and:

[10, 15, 10]

If your algorithm selects 15 first, both 10s become unavailable. It is then impossible to select the required two slices.

The optimal choice is to select both 10s, giving a total of 20.

A greedy choice can also produce a valid but suboptimal result. For k = 2 and [10, 20, 25, 20, 10], selecting 25 followed by an available 10 gives 35. Selecting both 20s instead gives 40.

### What you will learn

You can approach the problem in two ways:

Dynamic Programming (DP): When considering a slice, you can select it and exclude its immediate neighbor, or skip it. How can you track the best total while also tracking the exact number of selected slices?

Advanced Data Structures: Can you design a priority queue (heap) system that allows the algorithm to revise an earlier choice when a better combination becomes available?

## Examples

You must select exactly 2 slices.
Selecting both 10s gives the maximum valid total.
get_max_pizza(2, [10, 15, 10])  returns 20

You must select exactly 2 slices.
The best choice is both 20s.
get_max_pizza(2, [10, 20, 15, 20, 10])  returns 40

You must select exactly 3 slices.
The only valid choice is all three 20s.
Selecting only the two 35s is not permitted.
get_max_pizza(3, [20, 35, 20, 35, 20])  returns 60

## Constraints

slices contains positive integers.
Let n be the number of elements in slices.
k is an integer satisfying 0 ≤ k ≤ ceil(n / 2), so selecting exactly k nonadjacent slices is always possible.
If k = 0, return 0.
An empty array is permitted when k = 0.
For a harder version with much larger inputs, try The Greedy Pizza Eater (Performance).