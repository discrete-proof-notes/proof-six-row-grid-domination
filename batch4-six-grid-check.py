def valid(word):
    padded = [0] + word + [0]
    for p, q, r in zip(padded, padded[1:], padded[2:]):
        for j in range(6):
            bit = 1 << j
            count = sum(bool(mask & bit) for mask in (p, r, q << 1, q >> 1))
            if count > 1 or (not q & bit and count != 1):
                return False
    return True


families = [
    ([25,0], [38,0,25,0], [38]),
    ([9,32,38,0], [25,0,38,0], [25]),
    ([25,1,36,36,1,25,0], [38,0,25,0], [38]),
    ([25,1,36,36,1,25,0], [38,0,25,0], [38,32,9]),
]
exceptions = [[18], [4,49], [12,33,33,12], [12,33,33,12,0,51]]
for prefix, block, suffix in families:
    assert prefix[-2:] == block[-2:]
    assert valid(prefix + suffix) and valid(prefix + block + suffix)
assert all(map(valid, exceptions))
assert sorted(len(p+s) for p, _, s in families) == [3,5,8,10]
print("Verified four repeatable blocks and four isolated lengths.")
