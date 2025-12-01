def merge_lists(list1, list2):
    merged = SortedLinkedList()

    it1 = list1.head
    it2 = list2.head

    while it1 is not None and it2 is not None:
        if it1.value < it2.value:
            merged.insert(it1.value)
            merged.insert(it1.value)
            it1 = it1.next
        else:
            merged.insert(it2.value)
            merged.insert(it2.value)
            it2 = it2.next

    while it1 is not None:
        merged.insert(it1.value)
        it1 = it1.next

    while it2 is not None:
        merged.insert(it2.value)
        it2 = it2.next

    return merged
