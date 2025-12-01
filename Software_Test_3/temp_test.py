import unittest
from Mutants.Mutant_30 import SortedLinkedList, merge_lists

def to_list(sll):
    """Convert SortedLinkedList to Python list."""
    return list(sll)

class TestMetamorphicRelations(unittest.TestCase):
    """
    Task 2 Metamorphic Testing 
    """

    # ---------- MR1: Duplicate Expansion ----------
    def test_mr1_duplicate_expansion(self):
        """
        MR1: merge(A+A, B) == merge(A,B) + merge(A,B)
        """
        print("\n[MR1] Duplicate Expansion")

        datasets = [
            ([1, 3], [2]),
            ([-1, 0, 5], [2, 4]),
            ([], [1, 2, 3]),
            ([10], [0, 1, 2]),
            ([-5, -2], [3, 9]),
        ]

        for A, B in datasets:
            with self.subTest(A=A, B=B):
                base = to_list(merge_lists(SortedLinkedList(A), SortedLinkedList(B)))
                A_dup = A + A
                follow = to_list(merge_lists(SortedLinkedList(A_dup), SortedLinkedList(B)))

                expected = base + base

                print(f"  ✔ Tested A={A} B={B}")
                self.assertEqual(follow, expected)

    # ---------- MR2: Input Scaling (Negation) ----------
    def test_mr2_input_scaling(self):
        """
        MR2: merge(kA, kB) == k * merge(A,B)
        Using k = -1
        """
        print("\n[MR2] Input Scaling (k = -1)")

        datasets = [
            ([1, 2], [3, 4]),
            ([-1, 0, 5], [2]),
            ([0], [10, 20]),
            ([-5, -3], [-2, 7]),
            ([1, 4, 9], []),
        ]

        k = -1

        for A, B in datasets:
            with self.subTest(A=A, B=B):
                base = to_list(merge_lists(SortedLinkedList(A), SortedLinkedList(B)))
                A_scaled = [k * x for x in A]
                B_scaled = [k * x for x in B]
                follow = to_list(merge_lists(SortedLinkedList(A_scaled), SortedLinkedList(B_scaled)))
                expected = sorted([k * x for x in base])

                print(f"  ✔ Tested A={A} B={B}")
                self.assertEqual(follow, expected)

if __name__ == '__main__':
    unittest.main(verbosity=1)
